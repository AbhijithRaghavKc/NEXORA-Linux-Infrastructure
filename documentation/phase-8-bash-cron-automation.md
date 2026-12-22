# Phase 8 – Bash and Cron Automation

## Objective
Automate routine NEXORA infrastructure health checks and system reporting using Bash scripts and cron scheduling.

## Scripts Implemented

### 1. service_health.sh
- Checks the status of eight NEXORA services.
- Identifies running and failed services.
- Returns an appropriate exit status.

### 2. disk_monitor.sh
- Monitors filesystem usage.
- Warning threshold: 80%.
- Critical threshold: 90%.
- Returns status codes based on disk usage.

### 3. system_report.sh
- Generates timestamped system health reports.
- Captures hostname, uptime, memory, disk usage and service status.
- Saves reports under `/srv/nexora/reports/`.

## Cron Automation

The following jobs are configured for user `akandanchira`:

| Schedule | Task |
|---|---|
| Every 5 minutes | NEXORA service health check |
| Every 15 minutes | Disk usage monitoring |
| Daily at 08:00 | System health report |

## Log Storage

Cron output is redirected to:

- `/srv/nexora/logs/service_health.log`
- `/srv/nexora/logs/disk_monitor.log`
- `/srv/nexora/logs/system_report.log`

## Verification

- All three scripts were executed manually and tested.
- The service health cron job executed successfully.
- All eight monitored NEXORA services reported healthy.
- Cron daemon is enabled and running.

## Outcome

Routine service monitoring, disk usage checks and system reporting are automated, reducing the need for manual infrastructure checks.
