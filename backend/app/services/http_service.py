import httpx
import html
import json
import logging
import re
import xml.etree.ElementTree as ET
from typing import Any
from urllib.parse import quote

from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.serialization import load_pem_public_key

from app.core import Settings, get_settings
from app.models.device import DeviceBase
from app.services.vendor_service import vendor_service
from app.services.protocol_common import apply_processing_rules, fetch_with_retries

logger = logging.getLogger(__name__)

class HTTPService:
    """Service for fetching device configuration over HTTP(S)."""

    @property
    def settings(self) -> Settings:
        """Current settings, resolved on every access so a settings reload never leaves a stale copy behind."""
        return get_settings()

    ### =============================================================================
    ### HTTPService Class Helper Functions
    ### =============================================================================

    @staticmethod
    def _render_placeholders(value: Any, context: dict[str, Any]) -> Any:
        """Recursively substitute '{{ key }}' and '{{ key | urlencode }}' placeholders using the given context."""
        def get_value(match: re.Match[str]) -> str:
            name, urlencode = match.groups()
            if name not in context:
                return match.group(0)
            return quote(str(context[name]), safe="") if urlencode else str(context[name])

        if isinstance(value, str):
            ### Matches placeholder tokens like "{{ username }}" (whitespace insensitive)
            return re.sub(r"\{\{\s*([a-zA-Z0-9_]+)\s*(\|\s*urlencode\s*)?\}\}", get_value, value)
        if isinstance(value, dict):
            return {key: HTTPService._render_placeholders(item, context) for key, item in value.items()}
        if isinstance(value, list):
            return [HTTPService._render_placeholders(item, context) for item in value]
        return value

    @staticmethod
    def _format_url_host(host: str) -> str:
        """Return the host as it has to appear in a URL.

        IPv6 addresses must be wrapped in brackets, otherwise their colons are read as the port separator
        (e.g. https://[2001:db8::1]:443). A zone ID like 'fe80::1%eth0' needs its '%' percent-encoded.
        """
        if ":" in host and not host.startswith("["):
            return f"[{host.replace('%', '%25')}]"
        return host

    @staticmethod
    def _encrypt_text(text: str, public_key: str) -> str:
        """Encrypt text with the RSA public key (PEM) of the device and return it as hex, like the login form of its web interface."""
        try:
            return load_pem_public_key(public_key.encode()).encrypt(text.encode(), padding.PKCS1v15()).hex()
        except ValueError as ex:
            raise RuntimeError("Can't encrypt with the public key of the device (invalid key or text too long)") from ex

    @staticmethod
    def _build_request_kwargs(step: dict[str, Any], context: dict[str, Any]) -> dict[str, Any]:
        """Build httpx request kwargs (method/url/body/headers/params) from a step."""
        method = str(step.get("method", "GET")).strip().upper() or "GET"
        raw_path = str(step.get("path", "")).strip()
        if not raw_path:
            raise RuntimeError("HTTP step requires a non-empty 'path'")

        path = HTTPService._render_placeholders(raw_path, context)
        headers = HTTPService._render_placeholders(step.get("headers", {}) or {}, context)
        params = HTTPService._render_placeholders(step.get("params", {}) or {}, context)

        kwargs: dict[str, Any] = {
            "method": method,
            "url": path,
            "headers": {str(key): str(val) for key, val in dict(headers).items()},
        }

        ### Only pass 'params' when set: httpx drops a query written in the path (e.g. a scraped link) whenever params are passed
        if params:
            kwargs["params"] = {str(key): str(val) for key, val in dict(params).items()}

        ### Request body: exactly one of json / form / body is expected
        if step.get("json") is not None:
            kwargs["json"] = HTTPService._render_placeholders(step.get("json"), context)
        elif step.get("form") is not None:
            form = HTTPService._render_placeholders(step.get("form"), context)
            kwargs["data"] = {str(key): str(val) for key, val in dict(form).items()}
        elif step.get("body") is not None:
            kwargs["content"] = HTTPService._render_placeholders(str(step.get("body")), context)

        return kwargs

    @staticmethod
    def _validate_status(response: httpx.Response, step: dict[str, Any]) -> None:
        """Raise when the response status is not accepted by the step definition."""
        expected = step.get("expected_status")
        if expected is None:
            ### Default: accept any 2xx status code
            if not (200 <= response.status_code < 300):
                raise RuntimeError(f"Unexpected HTTP status {response.status_code}")
            return

        expected_codes = [expected] if isinstance(expected, int) else list(expected)
        if response.status_code not in {int(code) for code in expected_codes}:
            raise RuntimeError(
                f"Unexpected HTTP status {response.status_code} (expected {expected_codes})"
            )

    @staticmethod
    def _read_response_value(spec: Any, body: str, label: str) -> Any:
        """Read one value from a response body, as defined by {json: "<dot.path>"} or {regex: "<pattern>"}.

        Raises:
            RuntimeError: If the value can't be found, so e.g. a failed login is reported as such.
        """
        if not isinstance(spec, dict) or ("json" not in spec and "regex" not in spec):
            raise ValueError(f"'extract' of request '{label}' must be {{json: ...}} or {{regex: ...}}")

        ### JSON handling
        if "json" in spec:
            try:
                value = json.loads(body)
            except json.JSONDecodeError as ex:
                raise RuntimeError(f"Response of '{label}' is not valid JSON") from ex
            ### '.' is the whole response
            keys = [] if spec["json"] == "." else str(spec["json"]).split(".")
            for key in keys:
                if not isinstance(value, dict) or key not in value:
                    raise RuntimeError(f"Response of '{label}' has no JSON value at '{spec['json']}'")
                value = value[key]
            return value

        ### Regex handling
        ### First capture group, or the whole match without groups
        match = re.search(str(spec["regex"]), body)
        if not match:
            raise RuntimeError(f"Response of '{label}' doesn't match the regex '{spec['regex']}'")
        value = match.group(1) if match.re.groups else match.group(0)
        ### 'html_unescape' decodes entities like '&amp;'
        return html.unescape(value) if spec.get("html_unescape") else value

    @staticmethod
    def _pretty_print_xml(text: str, label: str) -> str:
        """Pretty-print an XML response so a backup diff shows the changed lines instead of one long line."""
        stripped = text.strip()
        ### Keep comments and processing instructions, ElementTree drops them by default
        parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True, insert_pis=True))
        try:
            root = ET.fromstring(stripped, parser=parser)
        except ET.ParseError as ex:
            raise RuntimeError(f"Response of '{label}' is not valid XML: {ex}") from ex
        ET.indent(root, space="  ")
        rendered = ET.tostring(root, encoding="unicode")
        ### Re-add the XML declaration, ElementTree doesn't keep it
        declaration = re.match(r"<\?xml[^>]*\?>", stripped)
        return f"{declaration.group(0)}\n{rendered}" if declaration else rendered

    @staticmethod
    def _remove_json_value(data: Any, path: str) -> None:
        """Remove the value at a dot path like 'relays.*.ison', where '*' is every item. A missing path is ignored."""
        key, _, rest = path.partition(".")
        if key == "*" and isinstance(data, (list, dict)):
            for item in data.values() if isinstance(data, dict) else data:
                HTTPService._remove_json_value(item, rest)
        elif isinstance(data, dict) and key in data:
            if rest:
                HTTPService._remove_json_value(data[key], rest)
            else:
                del data[key]

    @staticmethod
    def _pretty_print_json(text: str, label: str, exclude: list[str]) -> str:
        """Pretty-print a JSON response with sorted keys and without the 'exclude' paths."""
        try:
            data = json.loads(text)
        except json.JSONDecodeError as ex:
            raise RuntimeError(f"Response of '{label}' is not valid JSON") from ex
        for path in exclude:
            HTTPService._remove_json_value(data, str(path))
        return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False)

    @staticmethod
    def _get_step_contexts(step: dict[str, Any], context: dict[str, Any]) -> list[dict[str, Any]]:
        """Return the placeholder values for every run of a request step. Without 'when' and 'for_each' it runs once.

        - when: {methods: "Script.List"} -> skip the request, unless the extracted 'methods' contain "Script.List"
        - for_each: "scripts" -> one run per object of the extracted list 'scripts', its fields become placeholders
        """
        try:
            ### when
            for name, item in (step.get("when") or {}).items():
                if item not in context[name]:
                    logger.debug("Skipping HTTP request '%s': '%s' doesn't contain '%s'", step.get("label"), name, item)
                    return []
            ### for_each
            if step.get("for_each"):
                return [{**context, **item} for item in context[step["for_each"]]]
        except KeyError as ex:
            raise ValueError(f"'when' or 'for_each' needs {ex}, which no earlier request has extracted") from ex
        return [context]

    async def _request_pages(
        self,
        client: httpx.AsyncClient,
        step: dict[str, Any],
        request_kwargs: dict[str, Any],
        label: str,
    ) -> str:
        """Request a JSON response that is split into pages and return it as one JSON text.

        'pagination' names the keys of the response: 'items' is the list, object or text to join and 'total' its full size.
        Devices that return the size left after the page instead use 'remaining'.
        """
        paging = step["pagination"]
        joined: Any = None
        total: int | None = None
        offset = 0

        ### Loop through pages until all items are retrieved
        while total is None or offset < total:
            params = {**request_kwargs.get("params", {}), "offset": str(offset)}
            response = await client.request(**{**request_kwargs, "params": params})
            self._validate_status(response, step)

            try:
                ### Text is split by bytes, so a page may end within a character. Such a character is only valid once joined
                page = json.loads(response.content.decode("utf-8", "surrogateescape"))
                items = page[paging["items"]]
                if isinstance(items, str):
                    items = items.encode("utf-8", "surrogateescape")
                end = offset + len(items)
                page_total = int(page[paging["total"]] if "total" in paging else end + page[paging["remaining"]])
            except (ValueError, KeyError, TypeError) as ex:
                raise RuntimeError(f"Response of '{label}' is not a valid page: {ex!r}") from ex

            if joined is None:
                joined, total = items, page_total
            else:
                joined = joined | items if isinstance(items, dict) else joined + items

            ### NEVER store an incomplete config
            wrong_page = page.get("offset", offset) != offset
            if wrong_page or page_total != total or end > total or (not items and end < total):
                raise RuntimeError(f"Response of '{label}' is incomplete or changed during the download")
            offset = end

        return json.dumps({paging["items"]: joined.decode("utf-8") if isinstance(joined, bytes) else joined})

    async def _run_step(
        self,
        client: httpx.AsyncClient,
        step: dict[str, Any],
        context: dict[str, Any],
        device: DeviceBase,
    ) -> dict[str, Any] | None:
        """Make the request of a step and return its output, or None if there is nothing to store."""
        ### Encrypted values become placeholders for this request
        for name, spec in (step.get("encrypt") or {}).items():
            context[str(name)] = self._encrypt_text(**self._render_placeholders(spec, context))

        request_kwargs = self._build_request_kwargs(step, context)
        label = str(step.get("label") or f"{request_kwargs['method']} {request_kwargs['url']}")
        label = self._render_placeholders(label, context).strip()
        logger.debug("HTTP backup request for '%s': %s", device.device_name, label)

        ### Make the HTTP request
        if step.get("pagination"):
            body = await self._request_pages(client, step, request_kwargs, label)
        else:
            response = await client.request(**request_kwargs)
            self._validate_status(response, step)
            body = response.text

        ### Extracted values become placeholders for the following requests
        for name, spec in (step.get("extract") or {}).items():
            context[str(name)] = self._read_response_value(spec, body, label)

        ### 'store: false' -> skip storing this output
        if not step.get("store", True):
            return None

        ### 'select' stores a single value of a JSON response
        output = body
        if step.get("select"):
            value = self._read_response_value({"json": step["select"]}, body, label)
            output = value if isinstance(value, str) else json.dumps(value)

        ### 'format' pretty-prints a single-line response, so its diff shows the changed lines
        output_format = str(step.get("format") or "").strip().lower()
        if output_format == "xml":
            output = self._pretty_print_xml(output, label)
        elif output_format == "json":
            output = self._pretty_print_json(output, label, step.get("exclude") or [])
        elif output_format:
            raise ValueError(f"Unknown format '{step['format']}' of request '{label}' (expected: xml or json)")

        if not output.strip():
            return None
        return {
            "command": label,
            "output": output,
            "show_command_in_config": bool(step.get("show_command_in_config", False)),
        }

    async def _logout(self, client: httpx.AsyncClient, step: dict[str, Any], context: dict[str, Any], device: DeviceBase) -> None:
        """End the session on the device."""
        try:
            response = await client.request(**self._build_request_kwargs(step, context))
            self._validate_status(response, step)
        except (httpx.HTTPError, RuntimeError) as ex:
            logger.warning("Logout from device '%s' failed: %s", device.device_name, ex)

    async def _collect_vendor_config(
        self,
        device: DeviceBase,
        vendor_id: str,
        *,
        scheme: str,
        port: int,
        default_timeout: int,
        verify_ssl: bool,
        context: dict[str, Any],
        redaction: bool | None = None,
    ) -> tuple[str, str | None]:
        """Fetch and assemble device configuration via vendor-defined HTTP requests."""
        ### Get configured 'http' section for the vendor
        http_config = vendor_service.get_http_config(vendor_id)
        if not http_config:
            raise ValueError(
                f"Vendor '{vendor_id}' has no 'http' backup configuration defined"
            )

        ### Get configured HTTP request steps for the vendor (equivalent to 'ssh.commands' in SSH/Telnet)
        raw_requests = http_config.get("requests")
        request_steps: list[dict[str, Any]]
        if isinstance(raw_requests, dict):
            request_steps = [raw_requests]
        elif isinstance(raw_requests, list):
            request_steps = [step for step in raw_requests if isinstance(step, dict)]
        else:
            request_steps = []
        if not request_steps:
            raise ValueError(f"Vendor '{vendor_id}' has no http.requests configured")

        ### Apply processing rules to the HTTP response
        processing_rules = vendor_service.get_processing_rules(vendor_id)

        base_url = f"{scheme}://{self._format_url_host(context['host'])}:{port}"
        context["base_url"] = str(httpx.URL(base_url)) # for {{ base_url }} vars in the vendor files
        base_headers = {
            str(key): str(val)
            for key, val in dict(self._render_placeholders(http_config.get("headers", {}) or {}, context)).items()
        }

        ### Basic or Digest auth is applied at the client level
        auth_config = http_config.get("auth") or {}
        auth_type = str(auth_config.get("type", "none")).strip().lower()
        ### 'auth.username' is for devices with a fixed user
        auth_username = str(auth_config.get("username") or context.get("username", ""))
        client_auth: httpx.Auth | None = None
        if auth_type == "basic":
            client_auth = httpx.BasicAuth(auth_username, context.get("password", ""))
        elif auth_type == "digest":
            client_auth = httpx.DigestAuth(auth_username, context.get("password", ""))
        elif auth_type != "none":
            raise ValueError(f"Unknown HTTP auth type '{auth_type}' (expected none, basic or digest)")

        captured_output: list[dict[str, Any]] = []
        async with httpx.AsyncClient(
            base_url=base_url,
            verify=verify_ssl,
            timeout=default_timeout,
            headers=base_headers,
            auth=client_auth,
            follow_redirects=True,
        ) as client:

            ### Config requests whose responses form the stored configuration
            logout: dict[str, Any] | None = None
            try:
                for step in request_steps:
                    for step_context in self._get_step_contexts(step, context):
                        output = await self._run_step(client, step, step_context, device)
                        if output:
                            captured_output.append(output)
                        logout = step.get("logout") or logout
            finally:
                ### Also log out if a request failed
                if logout:
                    await self._logout(client, logout, context, device)

        ### Assemble config body from every request's full response (mirrors SSH/Telnet body)
        config_outputs: list[str] = []
        for chunk in captured_output:
            output = str(chunk.get("output", "")).strip()
            if not output:
                continue
            if bool(chunk.get("show_command_in_config", False)):
                label = str(chunk.get("command", "")).strip()
                if label:
                    output = f"### Source: {label}\n{output}"
            config_outputs.append(output)

        ### Build and check the raw configuration output
        raw_config = "\n\n".join(output for output in config_outputs if output)
        if not raw_config:
            raise RuntimeError("HTTP backup requests completed but returned empty config output")

        ### Reuse the shared vendor processing pipeline (strip_patterns, redaction, etc.)
        processed_config = apply_processing_rules(raw_config, processing_rules, redaction=redaction)

        ### HTTP backups have no separate metadata section
        return processed_config, None

    ### =============================================================================
    ### HTTPService Class PUBLIC Functions
    ### =============================================================================

    async def get_config(
        self,
        device: DeviceBase,
        *,
        device_config: dict[str, Any] | None = None,
    ) -> tuple[str, str | None]:
        """Get device configuration plus optional metadata via HTTP(S)."""
        device_config = device_config or self.settings.get_device_config(device.group, device.device_name)

        protocol = str(device_config.get("protocol") or "").strip().lower()
        if protocol not in {"http", "https"}:
            raise ValueError(
                f"Device '{device.device_name}' in group '{device.group}' requires an HTTP(S) protocol for http_service.py"
            )

        ### Filter for required HTTP(S) config values
        timeout_seconds = int(device_config["timeout"])
        retry_count = int(device_config["retry"])
        vendor_id = str(device_config["vendor"]).strip()
        default_port = 443 if protocol == "https" else 80
        device_port = int(device_config.get("port") or default_port)
        verify_ssl = bool(device_config.get("verify_ssl", True))
        redaction = device_config.get("redaction") # group/node override, None keeps the vendor setting
        device_username = str(device_config.get("username") or "").strip()
        device_password = str(device_config.get("password") or "").strip()

        async def fetch_once() -> tuple[str, str | None]:
            context: dict[str, str] = {
                "host": str(device.ip_address),
                "username": device_username,
                "password": device_password,
            }
            return await self._collect_vendor_config(
                device=device,
                vendor_id=vendor_id,
                scheme=protocol,
                port=device_port,
                default_timeout=timeout_seconds,
                verify_ssl=verify_ssl,
                context=context,
                redaction=redaction,
            )

        ### Try to fetch config from device, applying retries on failure
        return await fetch_with_retries(
            device,
            fetch_once,
            max_attempts=retry_count + 1,
            timeout_seconds=timeout_seconds,
            protocol_label="HTTP",
            timeout_exceptions=(httpx.TimeoutException,),
        )

### Singleton instance
http_service = HTTPService()
