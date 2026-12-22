# NEXORA – Enterprise Linux Infrastructure & Operations Management

## Project Overview

NEXORA is an enterprise-style Linux infrastructure project built using AlmaLinux 9.

It simulates the IT infrastructure of a fictional organisation, Nexora Technologies, with 100 employees across five departments.

The project demonstrates practical Linux system administration, infrastructure management, security, monitoring, automation, backup and recovery, and incident troubleshooting.

## Key Features

- Five-department document management portal with upload and download functionality.
- Dedicated Linux worker accounts and IPC groups for departmental isolation.
- Unix domain socket communication between Flask and departmental workers.
- Department-based access controls and IT Admin department switching.
- SSH hardening, firewall restrictions and persistent audit rules.
- Nagios Core monitoring for nine NEXORA services.
- System logging, audit investigation and log rotation.
- Bash scripts for service health checks, disk monitoring and system reports.
- Cron-based scheduled automation.
- Protected automated backups with SHA-256 integrity verification.
- Tested database and application file recovery.
- Incident troubleshooting and service recovery exercises.

## Project Screenshots

### NEXORA Dashboard
![NEXORA Dashboard](screenshots/01-nexora-dashboard.png)

### Department Document Management
![HR Document Management](screenshots/02-hr-document-management.png)

### Department Selection
![Department Selection](screenshots/03-department-selection.png)

### Finance Department Switching
![Finance Department](screenshots/04-finance-department-switching.png)

### Infrastructure Monitoring – Nagios
![Nagios Monitoring](screenshots/05-nexora-nagios-monitoring.png)

### Linux Services and Unix Domain Sockets
![NEXORA Services and Sockets](screenshots/06-nexora-services-and-sockets.png)

### Backup Verification
![Backup Verification](screenshots/07-nexora-backup-verification.png)

## System Architecture

[View the NEXORA System Architecture](documentation/architecture.md)

## Technology Stack

| Technology | Purpose |
|---|---|
| AlmaLinux 9 | Server operating system |
| Bash | Administrative automation |
| Nginx | Web services |
| Flask / Gunicorn | Web application |
| MySQL | Database management |
| Nagios Core | Infrastructure monitoring |
| systemd  | Service management |
| Unix Domain Sockets  | Inter-process communication |
| Auditd  | Security auditing |
| Journald / rsyslog  | System logging |
| Cron  | Scheduled automation |
| SHA-256  | Backup integrity verification |
| SSH | Remote administration |
| Firewalld | Firewall management |
| SELinux (deferred) | Security hardening not enabled |
| ACL | Access control |
| Git | Version control |

## Organisation Structure

| Department | Employees |
|---|---:|
| IT | 15 |
| HR | 15 |
| Finance | 20 |
| Operations | 30 |
| Management | 20 |
| **Total** | **100** |

The lab uses representative Linux accounts rather than creating all 100 employee accounts.

## Project Progress

| Phase | Description | Status |
|---|---|---|
| 1 | Infrastructure Discovery and Design | Complete |
| 2 | User, Group and Access Management | Complete |
| 3 | Storage Management | Complete |
| 4 | Networking and SSH Administration | Complete |
| 5 | Enterprise Web Infrastructure | Complete |
| 6 | Security Hardening | Core controls complete; SELinux deferred |
| 7 | Logging, Auditing and Monitoring | Complete |
| 8 | Bash and Cron Automation | Complete |
| 9 | Backup and Recovery | Complete |
| 10 | Incident Management and Troubleshooting | Complete |
| 11 | Documentation and Portfolio | In Progress |

## Phase Documentation

Detailed implementation notes and verification results are maintained in the documentation directory.

- [System Architecture](documentation/architecture.md)
- [Phase 2 – User, Group and Access Management](documentation/phase-2-user-group-access-management.md)
- [Phase 3 – Storage Management](documentation/phase-3-storage-management.md)
- [Phase 4 – Networking and SSH Administration](documentation/phase-4-networking-ssh-administration.md)
- [Phase 5 – Enterprise Web Infrastructure](documentation/phase-5-enterprise-web-infrastructure.md)
- [Phase 6 – Security Hardening](documentation/phase-6-security-hardening.md)
- [Phase 7 – Logging, Auditing and Monitoring](documentation/phase-7-logging-auditing-monitoring.md)
- [Phase 8 – Bash and Cron Automation](documentation/phase-8-bash-cron-automation.md)
- [Phase 9 – Backup and Recovery](documentation/phase-9-backup-recovery.md)
- [Phase 10 – Incident Management and Troubleshooting](documentation/phase-10-incident-management.md)

## Phase 1 – Infrastructure Design

- Inspected the AlmaLinux server.
- Documented existing storage and network configuration.
- Designed the departmental access model.
- Established the NEXORA directory structure.

## Phase 2 – User and Group Management

- Created five departmental groups.
- Created five representative employee accounts.
- Configured departmental directory ownership.
- Implemented SetGID and default ACLs.
- Created shared-resource access.
- Tested departmental isolation.
- Tested cross-department collaboration.
- Verified unauthorised access prevention.

## Phase 3 – Storage Management

- Implemented additional virtual disk storage.
- Created and formatted partitions using XFS.
- Configured persistent mounting.
- Updated `/etc/fstab`.
- Verified mounted storage.

## Phase 4 – Networking and SSH Administration

- Inspected network interfaces and routing.
- Verified DNS resolution and external connectivity.
- Configured and tested SSH remote administration.
- Verified public-key authentication.
- Inspected firewall zones and rules.
- Tested remote Apache connectivity.

## Phase 5 – Enterprise Web Infrastructure

- Integrated a Flask-based departmental document portal.
- Configured Nginx and Gunicorn.
- Implemented five independent departmental workers.
- Created dedicated Linux worker accounts and IPC groups.
- Implemented Unix domain socket communication.
- Configured systemd worker services and security hardening.
- Implemented departmental document listing, upload and download.
- Added department-based access controls.
- Implemented IT Admin department switching.
- Tested departmental isolation and document operations.
- Committed and pushed the implementation to GitHub.

## Incident Management and Troubleshooting

Five practical incident scenarios were simulated, investigated and resolved:

- **HR worker failure:** Diagnosed a stopped systemd worker and restored its service and socket.
- **Nginx failure:** Investigated web server downtime, restarted Nginx and verified HTTP availability.
- **Permission failure:** Investigated a file access denial and corrected file ownership.
- **Disk usage investigation:** Analysed filesystem utilisation and identified storage status.
- **Network connectivity:** Inspected listening ports and verified local web connectivity.

## Project Environment

- OS: AlmaLinux 9.8
- Virtualisation: Oracle VirtualBox
- Hostname: linux-lab01
- Architecture: ARM64 (aarch64)

## Disclaimer

NEXORA is an independently developed educational portfolio project. It simulates enterprise infrastructure in a controlled virtual environment and is not a production deployment.

## Phase 6 – Security Hardening

- Hardened SSH authentication and disabled root login.
- Restricted selected firewall services to the VirtualBox host-only network.
- Removed unnecessary broad firewall access.
- Configured persistent audit rules for identity, SSH and systemd changes.
- Tested audit event detection.
- Verified NEXORA services, firewall and audit service.
- Documented SELinux activation failure and recovery; SELinux remains disabled.

## Phase 7 – Logging, Auditing and Monitoring

- Configured system logging with journald and rsyslog.
- Configured log rotation.
- Implemented persistent audit monitoring with auditd.
- Installed and configured Nagios Core.
- Created custom monitoring checks for nine NEXORA services.
- Validated monitoring configuration and service states.

## Phase 8 – Bash and Cron Automation

- Developed service health-check scripts.
- Created disk usage monitoring scripts with warning and critical thresholds.
- Automated system health report generation.
- Configured scheduled tasks using cron.
- Verified script execution and service health logging.

## Phase 9 – Backup and Recovery

- Developed automated database and application backup scripts.
- Created protected backup storage.
- Implemented SHA-256 checksum verification.
- Configured daily backup scheduling and seven-day retention.
- Tested database restoration and application file recovery.

## Phase 10 – Incident Management

- Simulated and resolved five infrastructure incidents.
- Investigated worker and web server failures.
- Troubleshot file permission errors.
- Analysed disk utilisation and network connectivity.
- Documented diagnosis, recovery and verification procedures.

## Phase 11 – Documentation and Portfolio

- Created system architecture documentation.
- Updated the GitHub project README.
- Consolidated implementation and verification records.
