# NEXORA – Enterprise Linux Infrastructure & Operations Management

## Project Overview

NEXORA is an enterprise-style Linux infrastructure project built using AlmaLinux 9.

It simulates the IT infrastructure of a fictional organisation, Nexora Technologies, with 100 employees across five departments.

The project demonstrates practical Linux system administration, infrastructure management, security, monitoring, automation, backup and recovery, and incident troubleshooting.

## Technology Stack

| Technology | Purpose |
|---|---|
| AlmaLinux 9 | Server operating system |
| Bash | Administrative automation |
| Apache / Nginx | Web services |
| Flask / Gunicorn | Web application |
| MySQL | Database management |
| Nagios Core | Infrastructure monitoring |
| SSH | Remote administration |
| Firewalld | Firewall management |
| SELinux | Security |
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

## Planned Corporate Scenarios

- Web server failures.
- Disk-space exhaustion.
- SSH access problems.
- Database failures.
- Permission errors.
- High CPU utilisation.
- Backup and recovery failures.
- Log investigation and troubleshooting.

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
