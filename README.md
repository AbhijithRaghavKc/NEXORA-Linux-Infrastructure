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
| 3 | Storage Management | Planned |
| 4 | Networking and SSH | Planned |
| 5 | Web and Database Infrastructure | Planned |
| 6 | Security Hardening | Planned |
| 7 | Logging and Monitoring | Planned |
| 8 | Bash and Cron Automation | Planned |
| 9 | Backup and Recovery | Planned |
| 10 | Incident Management | Planned |
| 11 | Documentation and Portfolio | In Progress |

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
