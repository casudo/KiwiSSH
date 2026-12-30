<div align="center">
  <img alt="Logo" src="readme_images/kiwissh_logo.png"></a>
  <br>
  <h1>KiwiSSH</h1>
  Backup your network device configurations with ease and keep track of changes.

  ---

  <!-- Placeholder for badges -->
  ![GitHub License](https://img.shields.io/github/license/casudo/KiwiSSH) ![GitHub release (with filter)](https://img.shields.io/github/v/release/casudo/KiwiSSH) ![GitHub action checks](https://img.shields.io/github/check-runs/casudo/KiwiSSH/main) ![GitHub issues](https://img.shields.io/github/issues/casudo/KiwiSSH) ![GitHub last commit](https://img.shields.io/github/last-commit/casudo/KiwiSSH)
</div>

# About KiwiSSH <!-- omit from toc -->

KiwiSSH is a network device configuration backup tool that connects to your devices via SSH, Telnet or HTTP/HTTPS, fetches their configurations, and stores them in git repositories for easy version control and change tracking. It also provides a user-friendly web interface to manage your devices, view backup logs, configuration changes over time and so on. It supports over 180+ device types with templates for any edge device.

It was created as better alternative to RANCID and Oxidized, with a focus on simplicity, ease of use, and modern technologies.

# Features <!-- omit from toc -->

The frontend offers:

- Dashboard (statistics, favorite devices, overview of KiwiSSH)
- Information-rich device list with filtering, search and favorite option, backup contribution calender, group and vendor belonging, status badge, config diff view, in-browser config file browser and more
- Config comparison between different devices (also across groups) to find missing config snippets, with ignore rules for the obvious differences like hostnames or IP addresses
- Overview of configured SSH profiles, vendors and groups for easy management and device tracking
- Detailed backup job logs with timestamps, status and error messages for each backup attempt
- Swagger API documentation

The backend provides:

- SSH/Telnet/HTTP/HTTPS connectivity to any kind devices for configuration backup
- Configurable backup schedules with cron expressions on global, group and device level
- Local git repositories for each device group to store configuration history and provide diff view
- Optional remote git repository support to push configuration changes to a central Git server (e.g. GitHub, GitLab, Gitea, etc.)
- Support for loading device lists from CSV or Ansible inventory files, PostgreSQL databases or HTTP APIs
- Configurable SSH/Telnet/HTTP/HTTPS options and backup commands per vendor, group and device, making it flexible to support a wide range of devices
- Configurable processing rules for captured configurations, including line stripping, cropping and regex-based redaction of sensitive information
- The ability to easily add support for new vendors by creating YAML configuration files that define how to interact with the device CLI and process the output
- RESTful API endpoints for device management, backup job logs, dry-run tests and configuration retrieval to enable integration with other tools and automation
- Optional Prometheus metrics with device, backup job and queue statistics, e.g. for Grafana dashboards and alerts

# Table of Contents <!-- omit from toc -->

- [Supported OS/Device Types](#supported-osdevice-types)
- [Screenshots](#screenshots)
- [Installation](#installation)
  - [Bare Metal](#bare-metal)
  - [Docker](#docker)
- [Configuration](#configuration)
  - [Environment Variables](#environment-variables)
  - [kiwissh.yaml](#kiwisshyaml)
    - [app](#app)
    - [application\_database](#application_database)
      - [PostgreSQL](#postgresql)
      - [SQLite](#sqlite)
    - [notifications](#notifications)
    - [sources](#sources)
      - [CSV File](#csv-file)
      - [PostgreSQL](#postgresql-1)
      - [HTTP](#http)
      - [Ansible Inventory](#ansible-inventory)
      - [Per-device overrides](#per-device-overrides)
    - [git](#git)
    - [groups](#groups)
    - [nodes](#nodes)
  - [Vendor folder](#vendor-folder)
    - [Vendor YAML file](#vendor-yaml-file)
      - [vendor](#vendor)
      - [session](#session)
      - [commands](#commands)
      - [http](#http-1)
      - [processing](#processing)
  - [SSH Profiles YAML file](#ssh-profiles-yaml-file)
- [FAQ](#faq)
  - [How do I setup a remote git location?](#how-do-i-setup-a-remote-git-location)
  - [When do I choose the global `git.remote` vs per-group overrides (`groups.<group>.git.remote`)?](#when-do-i-choose-the-global-gitremote-vs-per-group-overrides-groupsgroupgitremote)
  - [fatal: Could not read from remote repository](#fatal-could-not-read-from-remote-repository)
  - [How do I rename a device?](#how-do-i-rename-a-device)
  - [Third Party Monitoring](#third-party-monitoring)
    - [Health endpoint](#health-endpoint)
    - [Backup job status](#backup-job-status)
    - [Prometheus metrics](#prometheus-metrics)
- [Future Goals](#future-goals)
- [Technical Documentation](#technical-documentation)
- [Contributing to KiwiSSH](#contributing-to-kiwissh)
- [License](#license)
- [Acknowledgements](#acknowledgements)
- [Support](#support)

# Supported OS/Device Types

For a detailed overview of supported OS/Device types, please refer to the [OS_TYPES.md](/backend/config/vendors/OS_TYPES.md) file.

# Screenshots

> [!NOTE]
> Screenshots as of version v2.8.0

![Dashboard](/readme_images/dashboard.png)

![Device List](/readme_images/devices.png)

![Device Details](/readme_images/device_detail.png)

![Compare Configs](/readme_images/compare.png)

![Vendors](/readme_images/vendors.png)

![Groups](/readme_images/groups.png)

![SSH Profiles](/readme_images/ssh_profiles.png)

![Backup Job Logs](/readme_images/backup_jobs.png)

---

# Installation

> [!TIP]
> It is completely optional to use KiwiSSH's frontend. Everything the frontend provides can be achieved through the backend API. The frontend is just a convenience for users who prefer a GUI.

## Bare Metal

To run KiwiSSH on your local machine without Docker, follow these steps:

1. Clone the repository
2. Navigate to the backend directory and install the required Python dependencies from `requirements.txt`
3. Copy [`kiwissh.yaml.example`](backend/config/kiwissh.yaml.example) to `config/kiwissh.yaml` and configure it
4. Run the backend using `python entrypoint.py`
5. Navigate to the frontend directory and install the dependencies with `npm install`
6. Start the frontend with `npm run dev`

## Docker

KiwiSSH uses separate Docker images for backend and frontend. The [example compose stack](docker-compose.yaml.example) also includes PostgreSQL for the application database. If you already have a PostgreSQL database up and running, or if you prefer the file-based [SQLite](#sqlite) backend, you may remove the PostgreSQL service from the compose file.

- Backend: FastAPI API service
- Frontend: Nginx serving the built Vue app and proxying `/api/*` to backend
- PostgreSQL: Application data storage (optional if using SQLite)

1. Update the [`docker-compose.yaml.example`](docker-compose.yaml.example) with the correct host paths, network, database credentials, and any desired environment variables or volume mounts. Use the same PostgreSQL connection values in your `kiwissh.yaml`.
2. Run the [`docker-compose.yaml.example`](docker-compose.yaml.example) file.
3. Open the UI at `http://<IP>:8123`.

> [!IMPORTANT]
> Persist the application database (PostgreSQL data directory, or the SQLite file) and KiwiSSH backup directories on the host. Data stored only inside a container is lost when that container is recreated.

> [!IMPORTANT]
> If you're using SSH key authentication (remote git push, device backup auth, or jumphost auth), mount your SSH material into `/home/kiwissh/.ssh` and ensure permissions are correct (typically `600` for private keys/config/known_hosts, owned by `kiwissh` uid:gid 1000:1000).

> [!NOTE]
> - API calls are available through the frontend proxy: `http://<IP>:8123/api/v1/...`
> - The backend image includes default `ssh_profiles.yaml` and `vendors/*.yaml` directly in `/config`
> - The backend always reads configuration from `/config`
> - You still need a valid `kiwissh.yaml` in `/config` and should persist `backups/` on a host volume

# Configuration

KiwiSSH can be configured using a combination of environment variables and a [YAML configuration file](backend/config/kiwissh.yaml.example). The YAML file contains the main configuration settings, while environment variables are used to define global, application-unspecific values for different deployments.

## Environment Variables

See the example [`backend/.env.example`](backend/.env.example) file. Either rename it to `.env` and fill in the values or set the environment variables directly in your deployment environment (e.g. Docker, systemd, etc.). KiwiSSH will automatically load these environment variables on startup.

> [!TIP]
> Environment variables always take precedence over the defaults defined in `config.py`.

> [!WARNING]
> Only the operational top-level settings in the `config.py` file can be overridden by environment variables. Nested and re-computed fields like `database_url` cannot be overridden!

| Variable Name | Description | Required | Default Value |
| ------------- | ----------- | -------- | ------------- |
| `KIWISSH_CONFIG_DIR` | Directory KiwiSSH reads its configuration from (`kiwissh.yaml`, `ssh_profiles.yaml`, `vendors/`). Defaults to `/config` in Docker, or the backend's bundled `config/` directory on bare-metal installs. | No | `/config` (Docker) / `../backend/config` (bare-metal) |
| `TZ` | Timezone for the application. This is used for timestamps in backup job logs and Git commit messages. | **No** | `UTC` |

## kiwissh.yaml

> [!IMPORTANT]
> Make sure to rename the example file [`kiwissh.yaml.example`](backend/config/kiwissh.yaml.example) to `kiwissh.yaml`. Your `kiwissh.yaml` is git-ignored so it won't conflict with future `git pull`s.

Below you'll find a detailed overview of all available configuration options in the `kiwissh.yaml` file. This file is the main configuration file for KiwiSSH and contains settings for the application, database connection, device sources, git integration, groups and nodes.

> [!IMPORTANT]
> Changes to the `kiwissh.yaml` file will require a restart of the backend and frontend applications to take effect.

> [!TIP]
> You can externalize large sections of your `groups` and `nodes` configuration into separate files using the `!include` tag. This helps keep your `kiwissh.yaml` file clean and makes automation easier. [Read more in the example file](backend/config/kiwissh.yaml.example).

### app

Full available options:

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `app.debug` | If set to true, the application will run in debug mode, which enables more verbose logging | No | `false` |
| `app.threads` | The maximum number of concurrent SSH sessions for backups. | No | `20` |
| `app.timeout` | The global connection timeout in seconds. This can be overridden for specific groups or nodes. | No | `30` |
| `app.retry` | The global retry count, which defines how many additional attempts should be made after the first failed attempt. This can also be overridden for specific groups or nodes. | No | `3` |
| `app.protocol` | Default protocol for device connections (`ssh`, `telnet`, `http` or `https`). | No | `ssh` |
| `app.metrics` | If set to true, the backend serves [Prometheus metrics](#prometheus-metrics) about devices, backup jobs and the backup queue at `/metrics`. | No | `false` |
| `app.api.host` | The host on which the API server will run. Should be set to 0.0.0.0 when running in Docker. | No | `127.0.0.1` |
| `app.api.port` | The port on which the API server will run. | No | `8000` |
| `app.api.cors_origins` | A list of allowed CORS origins for the API server. | No | `["http://localhost:5173", "http://127.0.0.1:5173"]` |
| `app.schedule.cron` | The cron expression for the global backup schedule. An empty string disables the schedule. | No | `0 2 * * *` |
| `app.schedule.timezone` | The timezone for the backup schedule. `app.schedule.TZ` is accepted as an alias. | No | `TZ environment variable or UTC` |
| `app.retention.enabled` | If set to true, log retention policies will be enforced. Will run every day at 03:00 UTC. | No | `false` |
| `app.retention.max_age_days` | Maximum age of backup job logs in days. Logs older than this will be deleted. | No | `90` |
| `app.retention.max_rows` | Maximum number of backup job logs to keep. Oldest logs will be deleted when this limit is exceeded. | No | `100000` |

### application_database

The `application_database` segment configures where KiwiSSH stores its application data (e.g. backup job logs, favorite devices, etc.). This storage is required for KiwiSSH to function properly. Two backends are supported, selected via `application_database.type`:

- `postgresql` (default): connects to an external PostgreSQL server.
- `sqlite`: a self-contained, file-based database that requires no external server.

> [!NOTE]
> The frontend always reads log lines through the backend API, so it works identically regardless of the chosen backend.
> It's still recommended to use PostgreSQL for production deployments, as it is more robust and scalable than SQLite.

#### PostgreSQL

> [!IMPORTANT]
> Make sure that the database exists and that the provided user has the necessary permissions to create tables and perform operations on the database. KiwiSSH will automatically create the required tables on startup.

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `application_database.type` | Set to `postgresql`. | No | `postgresql` |
| `application_database.host` | The host of the PostgreSQL database. | **Yes** | - |
| `application_database.port` | The port of the PostgreSQL database. | No | `5432` |
| `application_database.database` | The name of the PostgreSQL database. | **Yes** | - |
| `application_database.username` | The username for the PostgreSQL database. | **Yes** | - |
| `application_database.password` | The password for the PostgreSQL database. | **Yes** | - |

#### SQLite

The SQLite database is a single file. The file and its parent directory are created automatically on startup if they do not exist. Relative paths are resolved against the configuration directory. When running in Docker, mount the file to persistent storage so data survives container recreation.

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `application_database.type` | Set to `sqlite`. | **Yes** | `postgresql` |
| `application_database.path` | Path to the SQLite database file (e.g. `kiwissh.db` or `/config/kiwissh.db`). | **Yes** | - |

### notifications

You can get notified if the backup of a device fails or succeeds.

**When to notify (trigger)?**

- `always`: Notify on every backup attempt regardless of the outcome (success or failure).
- `failure`: Notify on every failed backup attempt, regardless of previous history.
- `failure_new`: Notify on a failed backup attempt **only** if the previous backup was "Successful", "No Changes", or if there is no previous history (first ever backup failure). This avoids notification fatigue by only alerting on new failures.

**Recovery:** When a device whose last backup failed is backed up successfully again ("Success" or "No Changes"), a "Backup Recovered" notification is sent, regardless of the trigger. Disable it with `notifications.notify_on_recovery: false`.

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `notifications.enabled` | Whether notifications are enabled. | No | `False` |
| `notifications.trigger` | The notification trigger. | No | `failure` |
| `notifications.large_diff_threshold` | The diff line count threshold for considering a backup change as "large". This can be used to trigger notifications only for significant changes. | No | `500` |
| `notifications.notify_on_recovery` | Send a "Backup Recovered" notification when a device that failed its last backup is backed up successfully again. | No | `True` |
| `notifications.type` | The type of notification. | **Yes** | - |
| `notifications.type.smtp.host` | The SMTP server host. | **Yes** | - |
| `notifications.type.smtp.port` | The SMTP server port. | No | `25` |
| `notifications.type.smtp.sender` | The sender email address. | **Yes** | - |
| `notifications.type.smtp.recipients` | The recipient email addresses (list). | **Yes** | - |
| `notifications.type.smtp.username` | The username for the SMTP server. | No | - |
| `notifications.type.smtp.password` | The password for the SMTP server. | No | - |
| `notifications.type.smtp.use_tls` | Whether to use STARTTLS. Change the port accordingly. | No | `False` |
| `notifications.type.smtp.use_ssl` | Whether to use SSL/TLS. Change the port accordingly. | No | `False` |
| `notifications.type.smtp.timeout_seconds` | Timeout in seconds for connecting to and talking with the SMTP server. | No | `10` |
| `notifications.type.webhook.url` | The webhook endpoint URL (must start with `http://` or `https://`). | **Yes** | - |
| `notifications.type.webhook.method` | The HTTP method used for the request. One of `POST`, `PUT`, `PATCH`. | No | `POST` |
| `notifications.type.webhook.format` | The payload shape the endpoint expects. `generic` sends a flat JSON body with all backup fields; `discord` sends a Discord-compatible `{"content": ...}` body. | No | `generic` |
| `notifications.type.webhook.headers` | Additional HTTP headers to send (e.g. an `Authorization` header). | No | - |
| `notifications.type.webhook.timeout_seconds` | Request timeout in seconds. | No | `10` |
| `notifications.type.webhook.verify_ssl` | Whether to verify the endpoint's TLS certificate. | No | `True` |

### sources

Configure where KiwiSSH load the devices to backup from. You can choose between loading the devices from a CSV file, an Ansible inventory file, a PostgreSQL database, or a generic HTTP endpoint.

> [!IMPORTANT]
> At least one source must be configured (and only one). The following fields are required for every device in the source: `group`, `device_name`, `ip_address`, `enabled`. A source can optionally carry [per-device overrides](#per-device-overrides) such as credentials or a port as well.

> [!NOTE]
> `ip_address` can be an IPv4 or IPv6 address or a hostname/FQDN.
>
> Invalid rows (e.g. unknown group, invalid address, invalid override value, a `device_name` that already appeared in an earlier row) are skipped, all other devices still load. Skipped rows are logged, returned by `POST /api/v1/devices/reload` and listed at `GET /api/v1/devices/source/skipped`, each with its row and the reason.

#### CSV File

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `sources.file` | Path to the CSV file containing the device entries. Absolute, or relative to the config directory. | **Yes** | - |

The devices will be loaded from the specified CSV file. The headers must be separated by commas like this:

[See an example CSV file here](backend/config/sources/devices.csv.example).

#### PostgreSQL

> [!IMPORTANT]
> Make sure that the database exists and that the provided user has the necessary permissions to read from the database.

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `sources.postgres.host` | The host of the PostgreSQL database containing the device entries. | **Yes** | - |
| `sources.postgres.port` | The port of the PostgreSQL database containing the device entries. | No | `5432` |
| `sources.postgres.database` | The name of the PostgreSQL database containing the device entries. | **Yes** | - |
| `sources.postgres.table` | The name of the PostgreSQL table containing the device entries. | **Yes** | - |
| `sources.postgres.username` | The username for the PostgreSQL database containing the device entries. | **Yes** | - |
| `sources.postgres.password` | The password for the PostgreSQL database containing the device entries. | **Yes** | - |

The `backup_jobs` table can grow quite large over time depending on the number of devices and backup frequency. To prevent the database from growing indefinitely, it's recommended to set up a regular maintenance job to clean up old backup job logs that are no longer needed. This can be done using a simple SQL query to delete old records based on a retention policy (e.g., delete logs older than 90 days). **We might implement this as a built-in feature in the future, but for now it's up to the user to set this up.**

> [!TIP]
> Consider backing up your PostgreSQL database(s) regularly, independently of KiwiSSH. We recommend [Databasus](https://github.com/databasus/databasus) for that.

#### HTTP

Loads devices from an HTTP(S) endpoint that returns a JSON array of device objects.

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `sources.http.url` | The HTTP(S) URL to fetch the device list from. Must start with `http://` or `https://`. | **Yes** | - |
| `sources.http.headers` | Map of HTTP request headers, e.g. an authentication token. | No | `{}` |
| `sources.http.map` | Maps KiwiSSH's canonical fields (`device_name`, `ip_address`, `group`, `enabled`) and optionally any [per-device override](#per-device-overrides) field to the field names in the JSON response. | **Yes** | - |
| `sources.http.default_group` | Fallback group used when a response item has no (mapped) group value. | No | - |
| `sources.http.items_key` | Key to locate the device list when the response is an object instead of a top-level array. | No | - |
| `sources.http.verify_tls` | Whether to verify the server's TLS certificate. | No | `true` |
| `sources.http.timeout` | Request timeout in seconds. | No | `10` |

By default, vendor, credentials and SSH profile are resolved from the matching `group` (and optional per-device `node`) configuration in `kiwissh.yaml`. Like every other source, the HTTP source can override them per device: add the fields to `sources.http.map` (see [Per-device overrides](#per-device-overrides)).

Whatever the outer shape, the device list must ultimately be a **JSON array of flat objects**, where each object holds the fields referenced by `sources.http.map`. KiwiSSH reads the mapped field names as **direct keys** on each item — it does not descend into nested objects or use object keys as device names.

The examples below all assume this map:

```yaml
map:
  device_name: hostname
  ip_address: ip
  group: group
```

**1. Top-level JSON array (no `items_key` needed)**

```json
[
  { "hostname": "device-01",  "ip": "192.168.1.2", "group": "fortigate-fws" },
  { "hostname": "device-02", "ip": "172.16.1.3", "group": "customer-abc-cisco-switch" }
]
```

**2. Array nested under a key (set `items_key` to that key)**

```json
{
  "devices": [
    { "hostname": "device-01",  "ip": "192.168.1.2", "group": "fortigate-fws" },
    { "hostname": "device-02", "ip": "172.16.1.3", "group": "customer-abc-cisco-switch" }
  ]
}
```

```yaml
sources:
  http:
    url: "https://example.com/api/devices"
    items_key: devices
    map:
      device_name: hostname
      ip_address: ip
      group: group
```

> [!WARNING]
> When an item has no mapped `group` value (missing or blank), the configured `sources.http.default_group` is applied. Similarly, when no `enabled` field is mapped or present, the device defaults to enabled.

> [!CAUTION]
> **Not supported:** an array whose items are keyed by device name (e.g. `[{ "device-01": { ... }, "device-02": { ... } }]`) or any structure where the mapped fields are not direct keys of each list item. The object keys carry no meaning to KiwiSSH — the device name always comes from the mapped `device_name` field.

> [!TIP]
> Since the HTTP source is generic, you can use it to load devices from any system that can provide a JSON array of devices. For example, you could use LibreNMS, NetBox, or any other inventory system that has an API endpoint returning device information in JSON format.
> 
> See how to [implement LibreNMS support here](https://github.com/casudo/KiwiSSH/discussions/44).

#### Ansible Inventory

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `sources.ansible` | Path to the Ansible inventory YAML file containing the device entries. Absolute, or relative to the config directory. | **Yes** | - |

The devices will be loaded from the specified Ansible inventory YAML file. The hosts must be defined under the appropriate groups. The `ansible_host` variable is used as the device address; falls back to the inventory host name if not set.

[See an example Ansible inventory YAML file here](backend/config/sources/inventory.yaml.example).

#### Per-device overrides

Every source can optionally carry per-device overrides next to the required fields. This is useful when credentials, ports or vendors differ per device and you don't want to maintain a `nodes.<device_name>` entry in `kiwissh.yaml` for each of them.

Supported fields: `username`, `password`, `enable_password`, `ssh_key_file`, `ssh_profile`, `vendor`, `protocol`, `port`, `timeout`, `retry`.

| Source | How to provide an override |
| ------ | -------------------------- |
| CSV File | Add a column named after the field, e.g. `password`. |
| PostgreSQL | Add a column named after the field to the source table. Override columns are only queried if they exist. |
| HTTP | Add the field to `sources.http.map`, e.g. `password: device_password`. |
| Ansible Inventory | Set a host variable named after the field, e.g. `password: ...`. |

Empty values are ignored, so the device falls back to the value of its group. Settings are resolved in this order, where later entries win: `app` defaults < `groups.<group>` < source overrides < `nodes.<device_name>`.

### git

KiwiSSH will always store the device configurations in local git repositories to provide diff view, history and download options. You can optionally set a remote git location to push the commits (the device config) to.

Commits are not pushed one by one: each group is pushed once the backup queue is empty, and at most every 60 seconds while backups are still running. If a push fails, the commits stay local and are pushed together with the next commit of that group.

> [!NOTE]
> KiwiSSH's commits dont trigger git's automatic cleanup, so it runs its own git maintenance to keep the repositories small and the device history fast. By default, it runs `git gc` and writes a commit-graph for each group every Sunday at 03:00, one group at a time. Backups and history lookups of a group wait until the maintenance of that group is finished, which usually only takes a few seconds. No backup history is removed.

> [!CAUTION]
> DO NOT delete the "backups" folder ever unless you want to lose all your local git repositories and their history.

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `git.local_path` | The local path where the git repositories for the device groups will be stored. Absolute, or relative to the config directory. | No | `/config/backups` |
| `git.commit_message_template` | The global template for the git commit messages. Available placeholders: `{group}`, `{device_name}`, `{timestamp}`. | No | `"Backup: {group}/{device_name} at {timestamp}"` |
| `git.remote.url` | The global remote git repository URL. Available placeholders: `{group}`. This can be overridden for specific groups. | No | - |
| `git.remote.branch` | The global remote git branch to push to. This can be overridden for specific groups. | No | `main` |
| `git.maintenance.enabled` | If set to false, the scheduled git maintenance is disabled. | No | `true` |
| `git.maintenance.cron` | The cron expression for the git maintenance schedule. Prefer weekday names like `sun`, since numeric weekdays start with `0` for Monday. | No | `0 3 * * sun` |
| `git.maintenance.timezone` | The timezone for the git maintenance schedule. | No | `TZ environment variable or UTC` |

### groups

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `groups.<group>.username` | The username for SSH authentication for devices in this group. | **Yes** | - |
| `groups.<group>.password` | The password for SSH authentication for devices in this group (optional when `ssh_key_file` is used). | No | - |
| `groups.<group>.enable_password` | Optional enable password for devices in this group. Vendor YAML `then` values can reference it with `{{ enable_password }}`. | No | - |
| `groups.<group>.ssh_key_file` | The private key file path for SSH authentication for devices in this group (alternative to password). | No | - |
| `groups.<group>.ssh_profile` | The SSH profile to use for devices in this group. This is used to determine the SSH options to use when connecting to the devices. Required only for the `ssh` protocol. | **Yes** (for `ssh`) | - |
| `groups.<group>.protocol` | Protocol to use for devices in this group (`ssh`, `telnet`, `http` or `https`). | No | Global `app.protocol` |
| `groups.<group>.port` | Protocol port for devices in this group. | No | `22` for `ssh`, `23` for `telnet`, `80` for `http`, `443` for `https` |
| `groups.<group>.verify_ssl` | Whether to verify the device TLS certificate for `https` backups. Set to `false` for self-signed certificates. | No | `true` |
| `groups.<group>.redaction` | Turns the vendor's [redaction rules](#processing) on (`true`) or off (`false`) for devices in this group. This overrides `processing.redaction.enabled` of the vendor YAML file. | No | Vendor `processing.redaction.enabled` |
| `groups.<group>.vendor` | The vendor of the devices in this group. This is used to determine the CLI commands (or HTTP requests) to run for fetching the configuration. | **Yes** | - |
| `groups.<group>.jumphost.hostname` | Jumphost hostname or IP for this group. If set, devices in this group are reached through this jumphost. | **Yes**, if `jumphost` | - |
| `groups.<group>.jumphost.port` | Jumphost SSH port. | No | `22` |
| `groups.<group>.jumphost.username` | Jumphost SSH username. | **Yes**, if `jumphost` | - |
| `groups.<group>.jumphost.password` | Jumphost SSH password (optional when `groups.<group>.jumphost.ssh_key_file` is used). | No | - |
| `groups.<group>.jumphost.ssh_key_file` | Jumphost private key file path (alternative to jumphost password). | No | - |
| `groups.<group>.jumphost.ssh_profile` | SSH profile for the jumphost connection. This is separate from `groups.<group>.ssh_profile` (device connection profile) and is required when a jumphost is configured. | **Yes**, if `jumphost` | - |
| `groups.<group>.timeout` | The SSH timeout in seconds for devices in this group. This overrides the global SSH timeout. | No | Global `app.timeout` |
| `groups.<group>.retry` | The SSH retry count for devices in this group. This overrides the global SSH retry count. | No | Global `app.retry` |
| `groups.<group>.schedule.cron` | The cron expression for the backup schedule for devices in this group. This overrides the global backup schedule. The `schedule` block replaces `app.schedule` as a whole, so always set both `cron` and `timezone`. | No | Global `app.schedule.cron` |
| `groups.<group>.schedule.timezone` | The timezone for the backup schedule for devices in this group. It is not inherited from `app.schedule.timezone`. | No | `TZ environment variable or UTC` |
| `groups.<group>.git.commit_message_template` | The git commit message template for this group. This overrides global `git.commit_message_template`. | No | Global `git.commit_message_template` |
| `groups.<group>.git.remote.url` | The remote git repository URL for this group. This overrides the global `git.remote.url`. | No | Global `git.remote.url` or if set globally |
| `groups.<group>.git.remote.branch` | The remote git branch to push to for this group. This overrides the global `git.remote.branch`. | No | Global `git.remote.branch` or `main` |

### nodes

> [!IMPORTANT]
> Group cannot be overridden on node level.

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `nodes.<device_name>.username` | The username for SSH authentication for this device. | No | `groups.<group>.username` |
| `nodes.<device_name>.password` | The password for SSH authentication for this device. | No | `groups.<group>.password` |
| `nodes.<device_name>.enable_password` | Optional enable password for this device. This overrides `groups.<group>.enable_password` and can be referenced from vendor YAML `then` values with `{{ enable_password }}`. | No | `groups.<group>.enable_password` |
| `nodes.<device_name>.ssh_key_file` | The private key file path for SSH authentication for this device. | No | `groups.<group>.ssh_key_file` |
| `nodes.<device_name>.ssh_profile` | The SSH profile to use for this device. This is used to determine the SSH options to use when connecting to the device. | No | `groups.<group>.ssh_profile` |
| `nodes.<device_name>.protocol` | Protocol override for this device (`ssh`, `telnet`, `http` or `https`). | No | `groups.<group>.protocol` or Global `app.protocol` |
| `nodes.<device_name>.port` | Port override for this device. | No | `groups.<group>.port` or `22` for `ssh`, `23` for `telnet`, `80` for `http`, `443` for `https` |
| `nodes.<device_name>.verify_ssl` | Node-level TLS verification override for `https` backups. | No | `groups.<group>.verify_ssl` |
| `nodes.<device_name>.redaction` | Turns the vendor's [redaction rules](#processing) on (`true`) or off (`false`) for this device. This overrides `groups.<group>.redaction` and `processing.redaction.enabled` of the vendor YAML file. | No | `groups.<group>.redaction` or vendor `processing.redaction.enabled` |
| `nodes.<device_name>.vendor` | The vendor of this device. This is used to determine the CLI commands (or HTTP requests) to run for fetching the configuration. | No | `groups.<group>.vendor` |
| `nodes.<device_name>.jumphost.hostname` | Node-level jumphost hostname/IP override. | **Yes**, if `jumphost` | `groups.<group>.jumphost.hostname` |
| `nodes.<device_name>.jumphost.port` | Node-level jumphost SSH port override. | No | `groups.<group>.jumphost.port` or `22` |
| `nodes.<device_name>.jumphost.username` | Node-level jumphost username override. | **Yes**, if `jumphost` | `groups.<group>.jumphost.username` |
| `nodes.<device_name>.jumphost.password` | Node-level jumphost password override. | No | `groups.<group>.jumphost.password` |
| `nodes.<device_name>.jumphost.ssh_key_file` | Node-level jumphost key file override. | No | `groups.<group>.jumphost.ssh_key_file` |
| `nodes.<device_name>.jumphost.ssh_profile` | Node-level jumphost SSH profile override. | **Yes**, if `jumphost` | `groups.<group>.jumphost.ssh_profile` |
| `nodes.<device_name>.timeout` | The SSH timeout in seconds for this device. This overrides the group and global SSH timeout. | No | `groups.<group>.timeout` or Global `app.timeout` |
| `nodes.<device_name>.retry` | The SSH retry count for this device. This overrides the group and global SSH retry count. | No | `groups.<group>.retry` or Global `app.retry` |
| `nodes.<device_name>.schedule.cron` | The cron expression for the backup schedule for this device. This overrides the group and global backup schedule. The `schedule` block replaces the group and global `schedule` as a whole, so always set both `cron` and `timezone`. | No | `groups.<group>.schedule.cron` or Global `app.schedule.cron` |
| `nodes.<device_name>.schedule.timezone` | The timezone for the backup schedule for this device. It is not inherited from the group or global `schedule.timezone`. | No | `TZ environment variable or UTC` |
| `nodes.<device_name>.git.commit_message_template` | The git commit message template for this device. This overrides group and global git commit templates. | No | `groups.<group>.git.commit_message_template` or global `git.commit_message_template` |

## Vendor folder

> Found at `/config/vendors`

Vendor YAML files define how KiwiSSH interacts with each device CLI and how captured output is processed before it is saved.

> [!IMPORTANT]
> Only the `{{ enable_password }}` placeholder is supported, and only in `then` values. If it resolves to an empty string (`""`), KiwiSSH sends Enter.

> [!TIP]
> You can create your own vendor YAML file by copying one of the existing ones and modifying it according to the CLI output of your devices. If you want to contribute your vendor file to the project, please create a Pull Request with the new vendor YAML file in the `config/vendors` folder.

> [!IMPORTANT]
> You should read the contents of the vendor YAML files for the device types you want to backup to understand which CLI commands are used to fetch the configuration and how the output is processed. You can always add your own `processing.strip_patterns` or `redaction.patterns` to further customize the output processing for your specific devices if needed.

### Vendor YAML file

Each vendor file contains these top-level sections:

- `vendor`: metadata (`id`, `name`, `description`)
- `session`: session-level output settings (`comment_prefix`, `prompt`, `pagination`, `login`, `include_metadata_in_config`)
- `commands`: command phases (`pre_backup`, `backup`, `post_backup`); you can nest protocol-specific overrides under `commands.ssh` or `commands.telnet`
- `http`: HTTP(S) backup definition used when a device/group sets `protocol: http` or `protocol: https` (`headers`, `auth`, `requests`)
- `processing`: optional output cleanup/redaction rules (shared by all protocols)

Each segment is explained in detail below.

> [TIP]
> You can override the vendor for a specific device in [kiwissh.yaml](#kiwisshyaml) under `nodes.<device_name>.vendor`.

#### vendor

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `vendor.id` | A unique identifier for the vendor. | **Yes** | - |
| `vendor.name` | The name of the vendor. | **Yes** | - |
| `vendor.description` | A brief description of the vendor. | No | - |

#### session

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `session.comment_prefix` | If set, command outputs will be prefixed with this string and rendered as comments in the saved config file. This is useful for adding metadata like command descriptions or timestamps directly in the config file. | No | `! ` |
| `session.prompt` | Optional prompt regex (or list of regexes) used to detect command completion in interactive shells. Match should cover the full prompt line. If omitted or invalid, KiwiSSH falls back to the built-in generic prompt pattern. | No | `[^\r\n=]*[A-Za-z0-9][^\r\n=]*[>#]\s*$` |
| `session.login` | Optional list of interactive login steps executed **inside** the SSH shell before backup commands run. Used for devices that require a second CLI login (e.g. a `User Name:` / `Password:` prompt) after the SSH connection is established. Each step is `{ expect: "<regex>", send: "<value>" }`; steps run in order. The placeholders `{{ username }}` and `{{ password }}` are replaced with the device's credentials configured on the group/node level. While waiting, prompts matching `session.pagination` are answered. Omit entirely for devices that present a prompt immediately. | No | - |
| `session.pagination.enabled` | Enables pagination prompt handling for this vendor. | No | `false` |
| `session.pagination.patterns` | Pagination pattern config. Supports a string, a list of regex strings, or a list of objects like `{ pattern: "...", response: "..." }`. Matching uses contains-style regex search against the normalized output line. When using object entries, `response` is configured per pattern and should be preferred. If `session.pagination` is omitted entirely, KiwiSSH falls back to built-in standard pagination detection patterns. The patterns are also answered during the `session.login` steps and while waiting for the first prompt, so they can answer login questions as well (e.g. a banner that has to be accepted with `yes`). | No | Built-in standard pagination pattern list |
| `session.include_metadata_in_config` | Controls whether outputs from `metadata: true` commands are prepended as a block in the saved config. Metadata is always present in the backup job log. | No | `false` |

#### commands

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `commands.<phase>` | A list of commands to run in the specified phase. Supported phases are `pre_backup`, `backup`, and `post_backup`. | **Yes** | - |

Steps run in a single interactive shell session in this order: `pre_backup` -> `backup` -> `post_backup`

Each item in the `commands.<phase>` list follows this structure:

```yaml
commands:
  backups:
    - command: "show running-config" # simple command
      description: "Get running configuration"
    - command: "another command here" # another simple command
    - command: "enable" # interactive command
      then: ["{{ enable_password }}"]
    - command: "logout" # another interactive command
      then:
        - "y"
        - "n"
```

You can use the following keys for each command step:

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `command` | Directly run the command on the device. | **Yes** | - |
| `then` | Optional interactive input sequence to send after `command`. Must be a YAML list (`then: ["value1", "value2", ...]`) with up to 5 entries. Empty strings are sent as Enter. String values may use `{{ enable_password }}` to inject the device enable password. | No | - |
| `description` | A brief description of the command. | No | - |
| `metadata` | If set to true, the output of this command will be saved as comment-prefixed metadata block in the backup job log. This is useful for adding important information to the backup job log. | No | `false` |
| `wait_for_prompt` | If set to false, KiwiSSH will not wait for the command prompt to return after running this command before proceeding to the next step. Use with caution. | No | `true` |
| `show_command_in_config` | If set to true, the command will be included directly in the main config body above its output, prefixed with the comment prefix. This provides better context for the captured output when viewing the saved config file. `show_command_in_config: true` and `metadata: true` cannot be used together and will fail validation. | No | `false` |

#### http

The `http` section defines how KiwiSSH fetches configuration when a device or group uses `protocol: http` or `protocol: https`. Credentials are still resolved from [kiwissh.yaml](#kiwisshyaml). The following placeholders can be used in any string value: `{{ username }}`, `{{ password }}`, `{{ host }}`, `{{ base_url }}` and every value extracted by an earlier request (`{{ <name> }}`). Use `{{ <name> | urlencode }}` to encode special characters of a value that is part of a URL.

```yaml
http:
  headers:                       # OPTIONAL default headers for every request
    Accept: "text/plain"
  auth:                          # OPTIONAL authentication flow
    type: "basic"                # none | basic | digest
  requests:                      # REQUIRED, full response bodies form the stored config
    - method: "GET"
      path: "/api/v2/monitor/system/config/backup"
      label: "system config backup"
      expected_status: [200]     # OPTIONAL, defaults to any 2xx
      show_command_in_config: true
    - method: "GET"
      path: "/api/device/modules"
      label: "installed modules"
      expected_status: [200]
      show_command_in_config: false
```

Requests run in order and share their cookies, so a login request keeps its session for the next ones. Responses can also feed later requests, e.g. a login that returns an API key:

```yaml
http:
  auth:
    type: "basic"
  requests:
    - label: "login"                 # exchange the credentials for an API key
      method: "POST"
      path: "/api/login"
      json: { user: "{{ username }}", password: "{{ password }}" }
      store: false                   # not part of the stored config
      extract:
        api_key: { json: "token" }   # or { regex: '<key>([^<]+)</key>' }
      logout: { path: "/api/logout" } # sent at the end, also if a later request fails
    - label: "configuration"
      path: "/api/config"
      headers: { X-API-Key: "{{ api_key }}" }
      show_command_in_config: true
```

JSON APIs often mix runtime state into the configuration, split it into several requests or don't support every request on every device. This example covers these cases (see [shelly_gen2.yaml](/backend/config/vendors/shelly_gen2.yaml) for a complete vendor file):

```yaml
http:
  requests:
    - label: "supported methods"
      path: "/rpc/ListMethods"
      store: false
      extract:
        methods: { json: "methods" }           # ["Config.Get", "Script.List", ...]
    - label: "configuration"
      path: "/rpc/Config.Get"
      format: "json"                           # one value per line, so diffs show what changed
      exclude: ["uptime", "relays.*.state"]    # runtime state, would create a new version on every backup
    - label: "scripts"
      path: "/rpc/Script.List"
      format: "json"
      when: { methods: "Script.List" }         # skipped if 'methods' doesn't contain it
      extract:
        scripts: { json: "scripts" }           # [{ "id": 1, "name": "main" }, ...]
    - label: "source code of {{ name }}"
      path: "/rpc/Script.GetCode"
      params: { id: "{{ id }}" }
      when: { methods: "Script.List" }
      for_each: "scripts"                      # one request per script, with its 'id' and 'name' as placeholders
      pagination: { items: "data", remaining: "left" }  # requests the next page until nothing is left
      select: "data"                           # store the source code only, not the JSON around it
```

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `http.headers` | Default headers sent on every request. | No | - |
| `http.auth.type` | Authentication mode: `none`, `basic` (HTTP Basic auth) or `digest` (HTTP Digest auth) using the device `username`/`password`. | No | `none` |
| `http.auth.username` | Username for devices with a fixed user. | No | Device `username` |
| `http.requests` | List of requests whose response bodies form the stored configuration. Each request supports `method`, `path`, `headers`, `params`, one of `form`/`json`/`body`, `label`, `expected_status`, `show_command_in_config` and the keys below. | **Yes** | - |
| `http.requests[].store` | Set to `false` for requests whose response isn't part of the config (login, lookups). | No | `true` |
| `http.requests[].extract` | Values to read from the response for later requests, as `<name>: { json: "<dot.path>" }` (`.` is the whole response) or `<name>: { regex: "<pattern>" }` (first capture group; `html_unescape: true` decodes entities like `&amp;`). The request fails if a value is missing. | No | - |
| `http.requests[].logout` | For login requests: request that ends the session, with the same keys as a normal request (`method`, `path`, `headers`, ...). It is sent after all other requests, also if one of them failed. Not sent if the login itself failed. A failed logout only logs a warning. | No | - |
| `http.requests[].encrypt` | For logins that need encrypted credentials: `<name>: { text: "<text>", public_key: "<PEM key>" }` encrypts the text with an RSA public key (PKCS#1 v1.5) and provides it hex encoded as `{{ <name> }}`. See [hp_instanton1930.yaml](/backend/config/vendors/hp_instanton1930.yaml) for an example. | No | - |
| `http.requests[].when` | Only run the request if an extracted list, object or text contains an item, as `{ <name>: "<item>" }`. | No | - |
| `http.requests[].for_each` | Name of an extracted list of objects. Runs the request once per object, whose fields can be used as placeholders. | No | - |
| `http.requests[].pagination` | For JSON responses that are split into pages. All pages are requested with the query parameter `offset` and joined. `items` is the key of the list, object or text to join. `total` is the key of the full size or use `remaining` for the key of the size left after the page. | No | - |
| `http.requests[].select` | JSON path of a single value to store instead of the whole response. | No | - |
| `http.requests[].format` | Pretty-print the stored response, so the diff of a single-line response shows the changed lines: `xml` or `json` (with sorted keys). The request fails if the response isn't valid. | No | - |
| `http.requests[].exclude` | JSON paths to remove from the stored response, e.g. runtime state (`relays.*.state`). `*` matches every item. Requires `format: json`. | No | - |

> [!NOTE]
> Every request (except `store: false`) stores its response body as a normal config backup. `show_command_in_config` and the `processing` rules (e.g. `strip_patterns`, `redaction`) behave the same way as for SSH/Telnet backups, so HTTP-fetched configs are stored and processed consistently.

#### processing

| Key | Description | Required | Default Value |
| --- | ----------- | -------- | ------------- |
| `processing.strip_patterns` | A list of regex patterns. Lines matching any of these patterns will be removed from the captured config before saving. | No | - |
| `processing.config_start` | A regex pattern that marks the start of the actual configuration in the CLI output. Lines before the matched line will be removed. | No | - |
| `processing.config_end` | A regex pattern that marks the end of the actual configuration in the CLI output. Lines after the matched line will be removed. | No | - |
| `processing.redaction.enabled` | If set to true, the patterns defined in `processing.redaction.patterns` will be applied to the captured config to redact sensitive information. Can be overridden per group/node with `groups.<group>.redaction` / `nodes.<device_name>.redaction`. | No | `false` |
| `processing.redaction.patterns` | A list of redaction rules. Each rule should contain a `search` regex pattern and a `replacement` string. | No | - |

> [!IMPORTANT]
> Redaction patterns are case-sensitive. To match regardless of case, start the `search` pattern with the `(?i)` inline flag, e.g. `(?i)^(set password) .+`.

**Processing behavior:**

- `processing` is optional; if no processing options are configured, config output is left unchanged
- `strip_patterns`: remove matching lines
- `config_start` / `config_end`: crop output to boundaries; if one side is missing, file edge is used
- `redaction.enabled` + `redaction.patterns`: apply replacements; `groups.<group>.redaction` / `nodes.<device_name>.redaction` override `redaction.enabled` without editing the vendor YAML file
- Each redaction rule uses `search` and `replacement`

## SSH Profiles YAML file

> Found at `/config/ssh_profiles.yaml`

SSH profiles define reusable options for SSH connections. Assign a profile via `groups.<group>.ssh_profile` and optionally override it per device with `nodes.<device_name>.ssh_profile`.

`known_hosts_policy` defines how the host key of a device or jumphost is checked:

| Policy | Unknown host | Host key changed |
| ------ | ------------ | ---------------- |
| `ignore` (default) | Connects | Connects |
| `auto_add` | Adds the host key to `~/.ssh/known_hosts` and connects | Connection fails |
| `strict` | Connection fails | Connection fails |

> [!NOTE]
> **Notes for the usage of** `auto_add`:
> - The first connection to a host is trusted without verification. Use `strict` and maintain `~/.ssh/known_hosts` yourself if you can't accept that.
> - In Docker, mount a volume to `/home/kiwissh/.ssh`. Otherwise, the saved host keys are **lost** when the container is recreated and every host is trusted again on its next connection.
> - If a host key changed for a good reason (e.g. the device was replaced), remove the old entry. The next connection adds the new key.
> - Host keys are saved per address and port. If different devices share the same address and port (e.g. behind different jumphosts), only the first one is added automatically. Add the host keys of the others to `~/.ssh/known_hosts` manually.

> [!NOTE]
> - Device and jumphost connections can use separate profiles (`ssh_profile` for devices, `jumphost.ssh_profile` for jumphosts)
> - Port and timeout are configured in group/node/app settings, not in SSH profiles

You can create your own SSH profile by adding a new entry to the `ssh_profiles.yaml` file. Each profile should have a unique name.

# FAQ

Frequently Asked Questions about the configuration of KiwiSSH.

## How do I setup a remote git location?

KiwiSSH can push local git commits via SSH to their remote repository. To set up the remote repositories (in general), follow these steps:

1. Create one remote repository per group.
   - If all groups live under one org, use one global template in `git.remote.url` with `{group}`.
   - If groups are spread across multiple organizations, set per-group overrides under `groups.<group>.git.remote.url`.
2. Ensure the branch from `git.remote.branch` (or per-group branch override) exists or can be created by the push user. Default is `main`.
3. Create an SSH keypair for KiwiSSH if you haven't already and add the public key to your Git provider.
4. Make sure the remote Git user has write access to the repositories
5. Run backup and confirm commits are present locally and remotely.

> [!TIP]
> Since KiwiSSH will use the local OpenSSH client to push commits to the remote repository, the SSH config file (`~/.ssh/config` or `C:\Users\user\.ssh\config`) can be used to manage SSH connection details for the Git provider (e.g. GitHub, GitLab, etc.) and set up things like SSH key usage, custom ports, etc.
>
> Example: `groups.<group>.git.remote.url: "ssh://git@gitea/customer-aaa/prod-firewalls.git"`
> Config in `~/.ssh/config`:
> ```
> Host gitea
>    HostName 192.168.24.4
>    Port 222
>    User git
>    IdentityFile ~/.ssh/kiwissh-client
> ```

## When do I choose the global `git.remote` vs per-group overrides (`groups.<group>.git.remote`)?

**Global:** You should use the global `git.remote` configuration if all your groups should push to the same remote organization/repository structure (for example one repository per group **under the same** organization on GitHub). In this case, you can use the `{group}` placeholder in the global `git.remote.url` to dynamically generate the remote URL for each group based on its name.
-> Example:`git.remote.url: git@github.com:<YOUR_ORGANIZATION_HERE>/{group}.git` will result in repositories like `<YOUR_ORGANIZATION_HERE>/customer-aaa.git`, `<YOUR_ORGANIZATION_HERE>/abc-company.git`, etc.

**Group overrides:** If your groups belong to different organizations or if you need more granular control over the remote URL each group, setup per-group overrides. In this case, you would leave the global `git.remote` configuration empty (aka remove it) and set the `git.remote.url` and optionally `git.remote.branch` for each group under `groups.<group>.git.remote`.
-> Example: Group 1 `groups.datacenter-firewalls.git.remote.url: ssh://git@192.168.45.25:222/company-abc/datacenter-firewalls.git`, Group 2 `groups.office-switches.git.remote.url: ssh://git@192.168.45.25:222/company-xyz/office-switches.git`

In the next example, the global `git.remote.url` is configured with a placeholder `{group}` which will be replaced by the actual group name for each group. All groups will use the global template except for `development-firewalls` which has a per-group override for the remote URL, so it will push to the specified SSH URL instead of the global template.

```yaml
git:
  local_path: "/config/prod/kiwissh/backups"
  remote:
    url: "ssh://git@github.com:<YOUR_ORGANIZATION_HERE>/kiwissh-{group}.git"

groups:
  development-firewalls:
    username: "admin"
    password: "password"
    vendor: "fortinet_fortigate"
    ssh_profile: "modern"
    git:
      remote:
        url: "ssh://git@github.com:dev_orga/development-firewalls.git"
        branch: "dev"
```

## fatal: Could not read from remote repository

If you encounter the error message ..

```bash
ERROR: Remote push failed for group <your-group>: Cmd('git') failed due to: exit code(128)
  cmdline: git push --porcelain -- origin main:main
  stderr: 'fatal: Could not read from remote repository.'
```

.. you should do `ssh git@<domain>` manual first to add the host to `~/.ssh/known_hosts`.

> [!TIP]
> In order to persistently keep the `known_hosts` file in Docker, make sure to mount a volume to `/home/kiwissh/.ssh` and ensure the permissions are correct to ensure successful SSH authentication when pushing even after restarting the container.

## How do I rename a device?

KiwiSSH identifies a device by its `device_name` and stores its config in `<git.local_path>/<group>/<device_name>.conf`. If you only rename the device in your source, KiwiSSH treats it as a new device: it creates a new file, the history starts again at version 1 and the old file stays in the git repository. Changing only the `ip_address` doesn't affect the stored config or its history.

To rename a device properly, rename its file in the git repository of the group as well:

1. Pick a time when no backup of the group is queued, running or about to start until step 4 is done. Otherwise, the file with the old name might be created again.
2. Rename the file in the git repository of the group. Run the commands as the user KiwiSSH runs as, so the files keep the correct owner. In Docker, open a shell in the backend container first (`docker exec -it kiwissh_backend sh`).
   ```bash
   cd <git.local_path>/<group> # Default: /config/backups/<group>
   git mv "<old-name>.conf" "<new-name>.conf" && git commit -m "Rename <old-name> to <new-name>"
   ```
3. Change the `device_name` in your source. If your `kiwissh.yaml` contains a [`nodes.<old-name>`](#nodes) entry, rename it as well. Otherwise, its overrides no longer apply to the device.
4. Click **Reload Devices from Source** on the Devices page. If you changed the `kiwissh.yaml`, restart the backend instead.
5. Trigger a backup of the device. It finishes with "No Changes", or with "Success" if the config itself has changed too (e.g. its hostname).
6. Update everything outside of KiwiSSH that uses the old name (e.g. [Third Party Monitoring](#third-party-monitoring)).

If a remote git location is configured, the rename is pushed together with the next backup commit of the group.

> [!NOTE]
> In KiwiSSH, the history of the device starts with the rename. All older versions are kept in git, use `git log -p --follow -- "<new-name>.conf"` to view them. Existing job logs stay under the old name and Prometheus metrics continue as a new series.

> [!IMPORTANT]
> Avoid giving the old name to another device of the same group. KiwiSSH would show the versions of the renamed device in its history.

> [!TIP]
> If the device was already backed up under its new name, `git mv` fails with `destination exists`. In this case, remove the old file instead: `git rm "<old-name>.conf" && git commit -m "Remove <old-name>"`. Its versions are kept in git, use `git log -p -- "<old-name>.conf"` to view them.

## Third Party Monitoring

You can monitor the status of your devices and backup jobs with third-party monitoring tools like Uptime Kuma, Icinga, Nagios, etc. by scraping the API endpoint `/api/v1/devices/{device_name}`. You can set up alerts based on the backup status (e.g. if the latest backup job failed or if no successful backup has been recorded for a certain period of time).

The endpoint will return the following information about the device:

> [!IMPORTANT]
> Response based on KiwiSSH Backend v2.4.0 (16.06.2026). Make sure to check the API documentation for the version you are using to confirm the response structure.

```json
{
  "device_name": "hostname.domain.tld",
  "ip_address": "10.30.243.42",
  "vendor": "cisco_ios",
  "group": "customer-abc-router",
  "ssh_profile": "modern",
  "protocol": "telnet",
  "port": 23,
  "enabled": true,
  "status": "backup_no_changes",
  "last_backup": "2026-06-16T07:34:00.299083Z",
  "last_backup_success": "2026-06-16T07:34:00.299083Z",
  "last_error": null,
  "backup_count": 31,
  "schedule": "0 5,19 * * * (Europe/Berlin)"
}
```

### Health endpoint

To monitor KiwiSSH itself, use `/api/v1/health`. It answers with HTTP `200` when all checks pass and with HTTP `503` as soon as one fails. The response lists every check:

```json
{
  "status": "unhealthy",
  "timestamp": "2026-11-09T10:15:00.123456Z",
  "version": "2.8.0",
  "checks": {
    "config_dir_exists": true,
    "main_config_exists": true,
    "ssh_profiles_loaded": true,
    "vendors_loaded": true,
    "database_connected": true,
    "backup_dir_writable": false,
    "scheduler_running": true,
    "queue_workers_alive": true
  }
}
```

| Check | Fails when |
| --- | --- |
| `config_dir_exists`, `main_config_exists` | The configuration directory or `kiwissh.yaml` is missing |
| `ssh_profiles_loaded`, `vendors_loaded` | No SSH profiles or vendor files were loaded |
| `database_connected` | The application database doesn't answer |
| `backup_dir_writable` | `git.local_path` is missing or not writable (e.g. wrong permissions or a read-only mount) |
| `scheduler_running` | The scheduler failed to start, so no scheduled backups run |
| `queue_workers_alive` | A backup queue worker died. Dead workers are restarted the next time a backup is queued |

Passing checks are left out of the access log, failing ones are logged.

### Backup job status

Triggering a backup via `POST /api/v1/backups/trigger/{device_name}` (or `POST /api/v1/backups/trigger` for a group) returns the job ID of every queued device in `job_ids`. Use it to follow the backup with `GET /api/v1/backups/status/{job_id}`:

```json
{
  "job_id": "0e827b3d-e99f-4ee5-bfef-6189064ba686",
  "device_name": "hostname.domain.tld",
  "group": "customer-abc-router",
  "status": "pending",
  "timestamp": "2026-11-09T12:49:42.593351Z",
  "error_message": null,
  "config_size_bytes": null,
  "duration_seconds": null
}
```

`status` goes from `pending` (queued) over `in_progress` to `success`, `no_changes` or `failed`.

The frontend receives these changes live over the **WebSocket** `/api/v1/backups/events`. If you put your own reverse proxy in front of KiwiSSH, make sure it forwards WebSocket connections (Traefik does by default). Otherwise, statuses only update when you reload the page.

### Prometheus metrics

KiwiSSH can serve statistics about its devices, backup jobs and backup queue as [Prometheus](https://prometheus.io/) metrics. Use them to build a Grafana dashboard and alerts that show anomalies like failing or outdated backups, shrinking configs or a growing queue. The endpoint is disabled by default. Enable it in `kiwissh.yaml` and restart the backend:

```yaml
app:
  metrics: true
```

The backend then serves the metrics at `http://<IP>:8000/metrics`. Like the API docs, they are **not** available through the frontend, so Prometheus has to reach the backend itself: run it in the same Docker network, or publish port `8000` of the backend container. Example scrape config:

```yaml
scrape_configs:
  - job_name: "kiwissh"
    scrape_interval: 30s
    static_configs:
      - targets: ["kiwissh_backend:8000"]
```

> [!WARNING]
> Like the rest of the API, the endpoint has no authentication. It contains the name, group and vendor of every device, so only make it reachable for your Prometheus server.

| Metric | Type | Labels | Description |
| --- | --- | --- | --- |
| `kiwissh_devices` | Gauge | `group`, `status` | Number of devices by the status of their last finished backup: `success` (a new config version was stored), `no_changes`, `failed`, `unknown` (never backed up) or `disabled` (disabled devices, whatever their last backup was). |
| `kiwissh_device_info` | Gauge | `device_name`, `group`, `vendor`, `protocol`, `enabled` | Always `1`, one series per device. Use it to count devices by vendor or to add its labels to other metrics. |
| `kiwissh_scheduled_devices` | Gauge | - | Number of devices with a scheduled backup. |
| `kiwissh_source_skipped_rows` | Gauge | - | Number of rows of the device source that were skipped as invalid during the last load. |
| `kiwissh_device_last_backup_successful` | Gauge | `device_name`, `group` | `1` if the last finished backup of the device was successful, `0` if it failed. |
| `kiwissh_device_last_backup_timestamp_seconds` | Gauge | `device_name`, `group` | Unix time the last backup of the device finished, successful or not. |
| `kiwissh_device_last_backup_success_timestamp_seconds` | Gauge | `device_name`, `group` | Unix time of the last successful backup of the device. |
| `kiwissh_device_last_config_change_timestamp_seconds` | Gauge | `device_name`, `group` | Unix time of the last backup that stored a new config version of the device. |
| `kiwissh_device_last_backup_duration_seconds` | Gauge | `device_name`, `group` | Duration of the last finished backup of the device. |
| `kiwissh_device_config_size_bytes` | Gauge | `device_name`, `group` | Config size of the device, as of its last successful backup. |
| `kiwissh_backup_jobs_total` | Counter | `group`, `status` | Finished backup jobs (`success`, `no_changes`, `failed`). |
| `kiwissh_backup_job_duration_seconds` | Histogram | `status` | Duration of the finished backup jobs. |
| `kiwissh_backup_job_records` | Gauge | `status` | Number of backup job logs in the application database (`pending`, `in_progress`, `success`, `no_changes`, `failed`). |
| `kiwissh_backup_jobs_queued_total` | Counter | `trigger` | Backup jobs added to the queue, by the `scheduler` or the `api` (manually triggered backups). |
| `kiwissh_backup_queue_wait_seconds` | Histogram | - | Time the backup jobs waited in the queue for a free worker. |
| `kiwissh_backup_queue_depth` | Gauge | - | Number of backup jobs waiting in the queue. |
| `kiwissh_backup_queue_workers` | Gauge | - | Number of running queue workers. Equals `app.threads`, unless workers died. |
| `kiwissh_backup_queue_workers_busy` | Gauge | - | Number of queue workers that are backing up a device right now. |
| `kiwissh_database_up` | Gauge | - | `1` if the application database answered, `0` if not. Without it, the metrics read from the database are missing: `kiwissh_devices`, `kiwissh_backup_job_records` and the last backup of the devices. |
| `kiwissh_build_info` | Gauge | `version` | Always `1`, the label holds the version of the backend. |
| `process_*`, `python_*` | - | - | CPU time, memory and open file descriptors of the backend process (Linux only) and details about its Python runtime. |

Good to know:

- Counters and histograms start at `0` whenever the backend starts, so query them with `rate()` or `increase()`.
- The `kiwissh_device_last_*` and `kiwissh_device_config_size_bytes` metrics are read from the backup job logs. They only exist for enabled devices, and only as long as there is a matching job log. A device that never had a successful backup has no `kiwissh_device_last_backup_success_timestamp_seconds`, and a config change that is older than the [log retention](#app) isn't known anymore.
- Every device adds up to 7 series. A scrape of 5,000 devices with a million backup job logs takes about half a second, so there is no need to scrape more often than every 30 seconds.
- Successful scrapes are left out of the access log.

Example queries for dashboards and alerts:

| Question | Query |
| --- | --- |
| How many devices are in which status? | `sum by (status) (kiwissh_devices)` |
| Which devices failed their last backup? | `kiwissh_device_last_backup_successful == 0` |
| Which devices have no successful backup for two days? | `time() - kiwissh_device_last_backup_success_timestamp_seconds > 2 * 86400` |
| How many enabled devices were never backed up? | `sum(kiwissh_devices{status="unknown"})` |
| Which configs changed within the last 24 hours? | `time() - kiwissh_device_last_config_change_timestamp_seconds < 86400` |
| Which configs lost more than half of their size within a day? | `kiwissh_device_config_size_bytes / (kiwissh_device_config_size_bytes offset 1d) < 0.5` |
| How many backups failed per group in the last hour? | `sum by (group) (increase(kiwissh_backup_jobs_total{status="failed"}[1h]))` |
| How long do successful backups take (95th percentile)? | `histogram_quantile(0.95, sum by (le) (rate(kiwissh_backup_job_duration_seconds_bucket{status!="failed"}[1h])))` |
| Which devices take the longest? | `topk(10, kiwissh_device_last_backup_duration_seconds)` |
| How long do backups wait for a free worker (95th percentile)? | `histogram_quantile(0.95, rate(kiwissh_backup_queue_wait_seconds_bucket[1h]))` |
| How busy are the queue workers? | `kiwissh_backup_queue_workers_busy / kiwissh_backup_queue_workers` |
| Which failed devices belong to which vendor? | `(kiwissh_device_last_backup_successful == 0) * on (device_name) group_left (vendor) kiwissh_device_info` |

---

# Future Goals

**Short Term:**

None

**Mid-term:**

- Update Ruff linter and formatter
- Add Vue linter/formatter?
- SCP support?

**Long Term:**

- i18n localization support
- Fix logging strings to use lazy formatting instead of f-strings ([Ruff G004](https://docs.astral.sh/ruff/rules/logging-f-string/)) (Add to ruff.toml)
- Swagger API documentation on GitHub Pages
- Optional share anonymouse usage data for statistics (needs opt-in, privacy policy and telemetry server)
- Login Screen, User management and RBAC (#99)
- Allow merging of multiple device sources
- Rename Draw.io page names to their actual filenames

---

# Technical Documentation

Please visit [TECHNICAL.md](TECHNICAL.md) for detailed technical documentation about the architecture and design decisions of KiwiSSH.

# Contributing to KiwiSSH

> [!IMPORTANT]
> If you would like to contribute to the project, please to a look at the [CONTRIBUTING.md](CONTRIBUTING.md) file for guidelines on how to contribute and the code of conduct.

# License

See [LICENSE](LICENSE) file for license information.

# Acknowledgements

KiwiSSH's vendor backup definitions were informed by the [Oxidized](https://github.com/ytti/oxidized) project, which is licensed under the Apache License 2.0. Specifically, some device CLI command sequences, prompt/secret regex patterns, and the general per-vendor model structure were adapted into KiwiSSH's own YAML format. No Oxidized source code was copied.

KiwiSSH is an independent project and is not affiliated with or endorsed by Oxidized. Many thanks to the Oxidized maintainers and community for their work.

# Support

I work on KiwiSSH in my free time and unpaid. If you find it useful and would like to support its development, consider supporting me with a coffee:

[![Buy Me a Coffee](https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/casudo)
