<!-- markdownlint-configure-file { "MD024": { "siblings_only": true } } -->

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Fortinet FortiGate: add common `strip_patterns` (@benasse)
- Huawei SmartAX: add pagination pattern for "---- More ( Press 'Q' to break ) ----" (thanks to @jhonnyzp)
- Added Ubiquiti UISP Switch model (thanks to @jhonnyzp)
- Shelly Gen1 and Gen2+ (Gen2, Gen3, Gen4) vendors (thanks to @jechtom)
- Raritan Xerus (PX3, PX4 PDUs) vendor (thanks to @jof)
- HPE Networking Instant On 1930 model (thanks to @dreamworks)
- Netgear Smart Managed Pro (without CLI) vendors via their web interface (thanks to @dreamworks)
- HTTP vendor files: support for JSON APIs with `format: json`, `exclude`, `select`, `pagination`, `when` and `for_each`, and `auth.username` for devices with a fixed user
- HTTP vendor files: `logout` to end the session after a login, `encrypt` for logins with RSA encrypted credentials, and the placeholders `{{ base_url }}` and `{{ <name> | urlencode }}`
- RTLPlayground vendor (thanks to @zoeimogen)
- HTTP vendor files: support for JSON APIs with `format: json`, `exclude`, `select`, `pagination`, `when` and `for_each`, and `auth.username` for devices with a fixed user
- Added SSH option `known_hosts_policy: auto_add` to SSH profiles, which saves the host key of unknown hosts to `~/.ssh/known_hosts` and rejects changed host keys. Before, it fell back to `ignore`

### Changed

- Updated text for `processing.redaction.enabled` indicator on the frontend
- Fortinet FortiOS: update `strip_patterns`
- Prompt pattern for Ubiquiti AirFiber to support Ubiquiti LTU devices (thanks to @jhonnyzp)
- Mimosa B11: support Mimosa C5x and C5c radios (thanks to @jhonnyzp)

### Fixed

- Cisco IOS: Prevent double-masking of server-key secrets (thanks to @Skorvol)
- UTF-8 decoding issues when using SSH
- Brocade FastIron: Accept factory-default system names in the prompt (thanks to @victorhooi and @lidongze1002)

## [2.9.0] - 2026-11-26

### Release Notes

- Frontend: v1.5.1 -> v1.6.0
- Backend: v2.8.0 -> v2.9.0

### Added

- Healthcheck for the backend Docker image, also included in the `docker-compose.yaml.example`
- Status of the backend checks on the "Dashboard" page
- `/backups/status/{job_id}` endpoint to fetch information about ongoing/finished backup jobs
- `/backups/events` WebSocket to listen for live events
- `/backups/dry-run/{device_name}` and `/backups/dry-run/status/{dry_run_id}` endpoints to trigger/fetch dry runs
  - A dry run will not store the config of the fetched device. It should be used to test connectivity and vendor file configurations
- Button on the device detail page to start a dry run
- Submenu on the device detail page to switch between "Backup History", "Configuration Browser" and "Configuration Diff" without scrolling too much
- `/backups/compare` endpoint to compare the configs of two different devices
- New page "Compare" in the frontend to compare the configs of two different devices with each other
- Hamburger menu on the device detail page to declutter the buttons in the header. "Favorite", "Download Latest" and "Trigger Backup" are the only buttons shown directly
- `strip_patterns` and `redaction.patterns` per vendor on the frontend's "Vendors" page
- Prometheus `/metrics` endpoint
  - To enable the `/metrics` endpoint, set the boolean `app.metrics` to `true` in `kiwissh.yaml`
- Redaction pattern to hide NTP auth keys for Lantronix IT Management Gateway OS (thanks to @ryanhoggpm)
- New redaction patterns for Cisco NXOS
- Sofinet SOFOS vendor (thanks to @torshhh)
- Section in the README.md which explains how to properly rename a device in KiwiSSH without destroying its config history

### Changed

- **BREAKING**: Merged the `/health/ready` endpoint into `/health`
- Updated the `/health` endpoint to show more information
- Updated the prompt regex for Fortinet FortiGate
- Updated redaction patterns for Juniper JunOS
- Improved error logging
- Various performance improvements
- Smaller back- and frontend improvements
- Bumped frontend dependencies

### Removed

- **BREAKING**: Removed `ignore_case` from `processing.redaction.patterns`. Switch to inline `(?i)` regex if you were using `ignore_case` before
- Auto-refresh functionality on the "Jobs" page, replaced by live updates via the backend's WebSocket

### Fixed

- Size of the backup contribution graph on the device detail page. It now uses the full width of the page and is rendered slightly bigger

## [2.8.0] - 2026-11-09

### Release Notes

- Frontend: v1.5.0 -> v1.5.1
- Backend: v2.7.1 -> v2.8.0

### Added

- Lantronix IT Management Gateway OS vendor (thanks to @ryanhoggpm)
- `strip_patterns` for Huawei VRP (thanks to @saimskywalker and @ntokos)
- Automatic git cleanup (default schedule: every week)

### Changed

- Normalized RouterOS 6 and 7 export timestamps (thanks to @AjMercury)
- Bumped backend and frontend dependencies

### Fixed

- Stray BEL characters from AWPlus pager output (thanks to @AjMercury)
- OneOS, Comware and H3C SecPath prompt variants (thanks to @AjMercury)
- `groups.<group>.git.remote.branch` not falling back to `git.remote.branch` if unset
- `ansible.sources` not being resolved against the config directory
- Smaller documentation issues

## [2.7.1] - 2026-10-30

### Release Notes

- Frontend: v1.5.0
- Backend: v2.7.0 -> v2.7.1

### Changed

- Updated backup commands for VyOS
- Updated backend dependencies

### Fixed

- Infinite loop while scanning for pagination patterns ([#103](https://github.com/casudo/KiwiSSH/issues/103), thanks to @superkaliiii)
- Strip patterns and backup commands for Garderos GRS
- Redaction patterns for Cisco NXOS
- Typo in the folder name for the pull request templates

## [2.7.0] - 2026-10-26

### Release Notes

- Frontend: v1.4.2 -> v1.5.0
- Backend: v2.6.0 -> v2.7.0

### Added

- Default timeout for SMTP notifications
- Trivial check in `/ready` to see if the DB is reachable
- `GitObjectNotFoundError` for `/backups`
- Recovery message type if notifications are enabled
- Logic to skip invalid rows in the device source #50
- API endpoint to list skipped devices on a reload (`/devices/source/skipped`)
- IPv6, domain and FQDN support in the device source field `ip_address`
- HTTP digest auth
- `extract` and `store` parameters for the HTTP config
- Config file browser in the device detail view
- Multiple vendors
  - Generic Linux
  - Generic Cisco-like
  - SonicWall SonicOS
  - Nokia SR OS and TiMOS
  - Planet SGS and WGS4215
  - Mimosa B11
  - Mikrotik SwOS (Lite)
  - Cambium PMP 450
  - Grandstream GSX
  - Cisco CE
  - Ingate SIParator
  - Palo Alto PanOS API
  - Zyxel OLT 1308

### Changed

- Updated API error codes to use code 500 instead of 200 with an error body in the JSON response
- Updated Pydantic backend models
  - Unknown keys in the `kiwissh.yaml` will now be ignored and logged
- Renamed vendor "Fiberstorm" to "Fiberstore"
- Updated `strip_patterns` for FortiOS
- Improved performance-related features such as caching and API requests
- Updated KiwiSSH.drawio
- Updated frontend dependencies

### Removed

- Local simulation

### Fixed

- `/reload` not reloading the backup schedule
- Bugs in `source_service.py` when loading devices
- Smaller bugs on the front- and backend

### Security

- Added secret redaction to API endpoints which return `password` or similar

## [2.6.0] - 2026-09-21

### Release Notes

- Frontend: v1.4.2
- Backend: v2.5.1 -> v2.6.0

### Added

- YAML load function to move the groups and nodes configuration into separate YAML files (#82, thanks to @superkaliiii)
- Device credentials can now be overridden from the device source too instead of only in the `kiwissh.yaml` (#54, thanks to @benasse)
- Webhook notifications in addition to SMTP (#46)
- Error handling if the PostgreSQL source table was not found (`NoSuchTableError`)
- A bunch of new vendors
  - Yadro KornfeldOS
  - Waystream iBOS
  - Westell WeOS
  - YAMAHA NVR/RTX series
  - Zhone OLT and MX
  - ZPE NodegridOS
  - ZTE C300 and C320 OLT series
  - Zyxel OS
  - SNR DCNOS
  - Speedtouch
  - Supermicro
  - Symantec SGOS
  - Telco and Trango Systems
  - Ubiquiti AirOS, AirFiber, EdgeOS and EdgeSwitch
  - Uplink EP4440
  - SmartByte LT-S822G
  - Seiko Solutions SmartCS and SmartCS mini
  - Siklu EtherHaul and Multihaul TG
  - QTECH
  - Quanta
  - Hatteras
  - Hillstone Networks StoneOS
  - Hirschmann Classic and HiOS
  - Grandstream Networks HT8xx
  - Avaya VOSS and BOSS
  - Arris C4CMTS
  - Cisco FireLinuxOS
  - Garderos GRS
  - Fujitsu 1FINITY and PRIMERGY
  - HP BladeSystem, MSA and MSM
  - MRV FiberDriver
  - NEC IX
  - Netgate TNSR
  - Netgear
  - Netonix

### Changed

- Updated Centec CNOS commands
- Updated `strip_patterns` for F5 TMOS and Cisco NXOS
- Updated prompt for Cisco AireOS
- Updated FastIron prompt to match the factory-default Ruckus ICX switch prompt
- Updated KiwiSSH.drawio backend diagrams
- Sorted `config.py` to increase readability
- Smaller QoL improvements

## [2.5.1] - 2026-08-19

### Release Notes

- Frontend: v1.4.2
- Backend: v2.5.0 -> v2.5.1

### Added

- Ability to send commands before the initial device prompt
- Support for SQLite (#62)
- Pagination for FastIron
- Redaction patterns for Dell OS6
- New command for Centec CNOS
- Various new vendors and models
  - Icotera 6400 series
  - H3C S6520X series
  - EdgeCore EdgeCOS
  - Huawei SmartAX series
  - Ericsson/Redback Minilink 6600 and IPOS
  - Extreme Networks EnterAsys B/C and 800 series
  - F5 F5OS and TMOS
  - Multiple Fiberstorm models
  - GCOM Technologies
  - Firebrick
  - Force10 DNOS and FTOS
  - IP Infusion OcNOS
  - Juniper ScreenOS
  - LANCOM LCOS
  - Lenovo Network OS
  - Mellanox MLNX-OS and Voltaire
  - MRV MasterOS
  - HP Comware
  - Various TPLink models
  - VSOL GPON OLT
  - OneAccess OneOS and TDRE
  - Radware AlteonOS
  - Raisecom
  - Riverbed SteelHead
  - Ruijie Networks RGOS
  - Pure Storage PurityOS
  - OpenBSD
  - Opengear

### Changed

- Improved standalone Docker Compose setup (#52, thanks to @benasse)
- Updated commands and regex for Huawei VRP (#51, thanks to @dagl0b3)
- Updated secret patterns for 6WIND VSR
- Updated dependencies

## [2.5.0] - 2026-07-15

### Release Notes

- Frontend: v1.4.1 -> v1.4.2
- Backend: v2.4.0 -> v2.5.0

### Added

- Support to fetch devices via an HTTP API source (#38)
  - Works with any API, e.g. LibreNMS (#35), NetBox, etc.
- Support to fetch devices via an Ansible inventory file (#40)
- Support for relative config paths (#36)
- Strip patterns for FortiOS to suppress noisy lines
- Pagination for AOS-CX, including updated commands
- Secret redaction patterns for JunOS
- Various vendors and OS models
  - 6WIND VSR
  - Acme Packet
  - AddPack
  - Adtran AOS and ADVA
  - Allied Telesis Alliedware Plus and Powerconnect
  - Arbor Networks ArbOS
  - Asterfusion AsterNOS
  - AudioCodes
  - Alcatel-Lucent
    - AOS
    - AOS7
    - AOS8
    - ISAM
    - SROS
    - Wireless
  - Accedian Networks AEN
  - Brocade
    - Vyatta
    - FOS
    - EFOS
    - FastIron
    - IronWare
    - NOS
    - 6910
    - SLX-OS
  - BDCOM
  - Calix AXOS
  - Cambium ePMP series
  - Centec Networks CNOS
  - Check Point GaiaOS
  - Ciena SAOS 6.x and 10.x
  - Cisco
    - AsyncOS
    - CatOS
    - ExaLink Fusion
    - NGA
    - SMA
    - SMB
    - UCS
    - Viptela
  - Coriant
    - TMOS
    - 8600
    - Groove
  - ComNet Microsemi Switch
  - Comtrol RocketLinx
  - Cumulus Linux
  - Dell
    - X-Series
    - OS6
    - OS10
    - PowerConnect
  - D-Link and D-Link NG
  - DCN
  - Datacom
  - ECI Telecom ECIapollo
  - Fortinet WLC
  - Mikrotik RouterOS
  - Motorola RFS
  - VyOS Networks VyOS
  - Westermo WeOS

### Changed

- Renamed `kiwissh.yaml` to `kiwissh.yaml.example` in order to prevent overrides via git pull (#36)
- Updated Pydantic model validators
- Updated the example docker-compose file
- Updated backend dependencies
- Updated frontend dependencies

### Fixed

- Regex patterns to detect faulty configs (#39)
- FortiGate prompt to support HA cluster on v7.6.7+
- Stripping of "voltage_on_poe-in" from Mikrotik RouterOS

## [2.4.0] - 2026-06-18

### Release Notes

- Frontend: v1.4.0 -> v1.4.1
- Backend: v2.3.0 -> v2.4.0

### Added

- Pagination controls at the top of the list on the "Jobs" page so users don't have to scroll all the way down to change pages
- Log retention service to keep the backup log space in control (disabled by default)
  - Delete jobs older than this many days (default 90 days)
  - Delete oldest jobs when total count exceeds this (default 100000)
  - If enabled, runs on startup and every day at 03:00 UTC
  - Can be triggered manually via `/api/v1/backups/retention/run`
- Banner in the UI if a new version is available on GitHub
- Notification service (currently via SMTP only)
  - Get notified on failed backups based on three triggers: `always`, `failure`, `failure_new` (explained in detail in the README.md)
  - Get notified on large diffs (+/- 500 lines, can be changed)

### Changed

- Updated Fortinet vendor files to add support for FortiOS 7.6.7
- Updated FortiGate vendor to redact UUIDs by default
- Increased SQLAlchemy pool size to support constant API calls without exhausting the queue
- Implemented various performance improvements, such as caching
- Small QoL fixes and improvements
- Updated front- and backend dependencies to the latest versions

## [2.3.0] - 2026-05-21

### Release Notes

- Frontend: v1.3.1 -> v1.4.0
- Backend: v2.2.1 -> v2.3.0

### Added

- Dedicated error classes for config fetch errors instead of using `RuntimeError`
- Secret redaction patterns for A10 ACOS
- Vendor Cisco IOS-XR
- Vendor Eltex
- "Download latest config" button next to the trigger backup and favorite buttons on the device detail page
- Limit and offset for the `GET /backups/history` endpoint
  - The frontend will now use the new pagination for faster loading times
- Backend API endpoint to fetch backup counts for the last N days (`GET /backups/history/graph/<device>`)
  - The backup contribution graph is now using this endpoint for faster loading times

### Changed

- Clicking on any successful backup on the device detail page will now open the corresponding job log
- Small QoL fixes and improvements

### Fixed

- "Config size too small" errors by making `_read_trailing_output` time-bounded instead of strictly chunk-bounded
  - In addition to that, added a safety net retry if the config was too small on the first run

## [2.2.1] - 2026-05-06

### Release Notes

- Frontend: v1.3.1
- Backend: v2.2.0 -> v2.2.1

### Fixed

- Local variable which couldn't be accessed because it was not associated with a value
- Asyncio timeouts for Telnet connections

## [2.2.0] - 2026-05-06

### Release Notes

- Frontend: v1.3.0 -> v1.3.1
- Backend: v2.1.0 -> v2.2.0

### Added

- Telnet support
- Ability to set the protocol used via `protocol`
- Frontend will now show the used protocol/port for a device/group

### Changed

- Renamed `ssh_port` to `port`
- Suppressed noisy GitPython debug log lines

### Fixed

- Large stale chunks resulting in an error by adding a bigger window
- Redaction pattern for FortiGate

## [2.1.0] - 2026-04-30

### Release Notes

- Frontend: v1.2.1 -> v1.3.0
- Backend: v2.0.0 -> v2.1.0

### Added

- Arista EOS vendor
- HPE Aruba IAP, AOS-W and AOS-CX
- Casa Systems vendor
- Citrix NetScaler vendor
- Cisco ASA and ACS
- Pagination handling regex for Juniper JunOS
- Ability to set `enable_password` per group/node which gets injected into the vendor's YAML `{{ enable_password }}`
- netcat in the backend Docker image
- Response text for triggering a backup via the small backup button
- Queue depth stat on the Dashboard and Job View page

### Changed

- Updated NXOS to hide the SNMPv3 private key
- Updated strip patterns for UniFi
- Updated HP Procurve to hide SNMP secrets
- Updated SONiC Enterprise backup commands and pagination prompt
- Updated Perle IOLAN backup commands and regex
- The git diff viewer now only shows the first 100 lines. If the diff is bigger, a "Show full diff" button is shown
- Changed Job List page emojis to SVGs
- Updated front- and backend dependencies

### Removed

- Unused `/tests` directory

### Fixed

- Pagination: Upon page switch it now scrolls to the top of the page

## [2.0.0] - 2026-04-24

### Release Notes

- Frontend: v1.2.0 -> v1.2.1
- Backend: v1.2.0 -> v2.0.0

### Added

- Device backup queue to queue backup jobs
- Config validation by config size diff and common CLI error patterns

### Changed

- **BREAKING**: Updated logic to handle interactive input. Your current vendor YAML files might become broken

  Deprecated old interactive input:

  ```yaml
  - type: "send_input"
    command: "enable"
    input: "<input here>"
  ```

  Please switch to:

  ```yaml
  - command: "logout"
    then: ["y", "n"]
  ```

  You can add up to five interactive commands in list form for the `then` parameter.
- **BREAKING**: Updated `/backups` API endpoint to use the new backup queue. The response has changed
- Reduced the amount of frontend fetches on the "Jobs" page to improve load time
- Improved pagination handling and timeout settings for large outputs
- Updated logic to wait for the initial prompt
- Enhanced command output sanitization with sent command handling

### Removed

- **BREAKING**: Removed graceful shell exit. In order to gracefully close the SSH connection, specify the logout commands in the `post_backup:` section in the vendor YAML. If not set, KiwiSSH will force-close the shell

## [1.2.0] - 2026-04-17

### Release Notes

- Frontend: v1.1.0 -> v1.2.0
- Backend: v1.1.0 -> v1.2.0

### Added

- Vendor Cisco AireOS
- Vendor HP Procurve (WIP!)
- Ability to override the `ssh_port` per group and node
- Visual feedback for the trigger backup button on device card/list/compactcard

### Changed

- Default vendor files and `ssh_profiles.yaml` will now be copied to `/config` inside the Docker image. No need to manually create them now unless you want to override them or add your own
- Updated vendor pagination handling to be more robust
- Frontend filters are now re-applied on page reload
- Moved function-level imports to top-level imports to comply with PEP8
- Small QoL changes

### Removed

- `KIWISSH_CONFIG_DIR`, `/config` is now enforced

### Fixed

- Filtered search not showing correctly when not on page 1
- Stuck jobs not getting marked as failed on restart

## [1.1.0] - 2026-04-15

### Release Notes

- Frontend: v1.0.2 -> v1.1.0
- Backend: v1.0.2 -> v1.1.0

### Added

- Ability to handle pagination by setting `session.pagination.patterns` and `session.pagination.response`. This feature is disabled by default and needs to be enabled per vendor via `session.pagination.enabled`
- Ability to set a jumphost-specific `ssh_profile` via `<group>.jumphost.ssh_profile` or `<node>.jumphost.ssh_profile`

### Changed

- Updated prompt detection logic to be more accurate

### Fixed

- Git diff view width being too large to fit on the screen

## [1.0.2] - 2026-04-12

### Release Notes

- Frontend: v1.0.1 -> v1.0.2
- Backend: v1.0.1 -> v1.0.2

### Added

- SSH key file support via `ssh_key_file`. Can be applied to groups and nodes
- Support for jumphosts via the `jumphosts` parameter. Can be applied to groups and nodes
- New commands and secret redaction for the Ubiquiti UniFi vendor

### Changed

- Moved YAML config validation from `entrypoint.py` to Pydantic models in `config.py`. It's unclear how to proceed with `entrypoint.py` yet
- Updated Pydantic model validators
- Updated frontend dependencies

## [1.0.1] - 2026-04-09

### Release Notes

- Frontend: v1.0.0 -> v1.0.1
- Backend: v1.0.0 -> v1.0.1

### Changed

- Switched build context of both Dockerfiles to be explicit instead of project root

### Fixed

- Prompt patterns showing in the metadata output

## [1.0.0] - 2026-04-08

### Release Notes

- Frontend: v1.0.0
- Backend: v1.0.0

### Added

- Initial release
