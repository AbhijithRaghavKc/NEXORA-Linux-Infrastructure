# Phase 10 – Incident Management and Troubleshooting

## Overview
This phase demonstrates practical incident response and troubleshooting across the NEXORA Linux infrastructure. Five controlled scenarios were simulated, diagnosed, and resolved or verified without damaging production data.

## Incident 1 – HR Worker Service Failure

**Simulation:** Stopped the NEXORA HR worker using systemd.

**Diagnosis:**
- Checked service status using `systemctl status`.
- Inspected service logs using `journalctl`.
- Confirmed the service had been stopped cleanly.

**Recovery:**
- Restarted the service using `systemctl start`.

**Verification:**
- Confirmed the service was active.
- Confirmed `/run/nexora-hr/worker.sock` existed with the expected ownership and permissions.

**Result:** HR worker service successfully restored.

## Incident 2 – Nginx Web Server Failure

**Simulation:** Stopped the Nginx service.

**Diagnosis:**
- Inspected Nginx logs using `journalctl`.
- Checked listening ports using `ss`.
- Confirmed port 80 had no listener.

**Recovery:**
- Restarted Nginx using systemd.

**Verification:**
- Confirmed Nginx was active.
- Validated configuration using `nginx -t`.
- Tested HTTP connectivity using `curl -I http://localhost`.
- Received HTTP 200 OK.

**Result:** Web server successfully restored.

## Incident 3 – File Permission Failure

**Simulation:** Created a temporary test file owned by root with restrictive `600` permissions.

**Diagnosis:**
- Inspected file ownership and permissions using `ls -l`.
- Checked the NEXORA service account using `id`.
- Confirmed `nexora_service` could not read the file.

**Recovery:**
- Changed ownership of the temporary test file to `nexora_service`.

**Verification:**
- Successfully accessed the file as `nexora_service`.

**Result:** Permission issue resolved. Temporary test files were removed.

## Incident 4 – Disk Usage Investigation

**Investigation commands:**
- `df -h` to inspect filesystem usage.
- `du -sh` to inspect directory sizes.

**Findings:**
- Root filesystem: 52% used.
- Boot filesystem: 58% used.
- Data filesystem: 42% used.
- Oracle filesystem: 3% used.
- EFI filesystem: 2% used.

**Result:** All inspected filesystems had sufficient free space. No cleanup was required.

## Incident 5 – Network and Connectivity Troubleshooting

**Investigation:**
- Used `ss -tlnp` to inspect listening TCP ports.
- Confirmed Nginx was listening on port 80.
- Confirmed Gunicorn was listening on `127.0.0.1:5000`.
- Tested the local portal using `curl -I http://localhost`.

**Verification:**
- Received HTTP 200 OK from Nginx.

**Result:** NEXORA web connectivity was healthy.

## Tools and Commands Practised

- `systemctl` – service management and recovery.
- `journalctl` – service log investigation.
- `ss` – listening port and network socket inspection.
- `curl` – HTTP connectivity testing.
- `ls`, `chmod`, `chown` – file permission troubleshooting.
- `df`, `du` – filesystem and directory usage investigation.
- `id` – user and group inspection.

## Outcome

Five controlled troubleshooting scenarios were completed. Service recovery, permission correction, filesystem investigation, log analysis, and network connectivity verification were demonstrated without intentionally damaging production data.
