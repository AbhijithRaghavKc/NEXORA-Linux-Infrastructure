# NEXORA - System Architecture

## Architecture Flow

```mermaid
flowchart TD
    U[Users] --> N[Nginx :80]
    N --> G[Gunicorn :5000]
    G --> F[Flask Portal]
    F <--> DB[(MySQL 8.4)]
    F <--> H[HR Worker]
    F <--> FN[Finance Worker]
    F <--> O[Operations Worker]
    F <--> M[Management Worker]
    F <--> I[IT Worker]

    H <--> HS[HR Unix Socket]
    FN <--> FS[Finance Unix Socket]
    O <--> OS[Operations Unix Socket]
    M <--> MS[Management Unix Socket]
    I <--> IS[IT Unix Socket]

    H --> HD[(HR Storage)]
    FN --> FD[(Finance Storage)]
    O --> OD[(Operations Storage)]
    M --> MD[(Management Storage)]
    I --> ID[(IT Storage)]

    S[Linux Users and IPC Groups] -.-> H
    S -.-> FN
    S -.-> O
    S -.-> M
    S -.-> I

    NAG[Nagios Monitoring]
    LOG[Logging and Audit]
    AUTO[Bash and Cron]
    AUTO --> BK[(Protected Backups)]
```

## Technology Stack

| Component | Technology |
|---|---|
| OS | AlmaLinux 9.8 |
| Web Server | Nginx |
| Application | Python / Flask |
| Application Server | Gunicorn |
| Database | MySQL 8.4 |
| Communication | Unix Domain Sockets |
| Service Management | systemd |
| Firewall | firewalld |
| Auditing | auditd |
| Monitoring | Nagios Core |
| Logging | journald / rsyslog |
| Automation | Bash / Cron |
| Backup | mysqldump, tar, SHA-256 |

## Overview

NEXORA is a Linux-based departmental document management platform. Nginx forwards web requests to the Flask application running through Gunicorn. Flask communicates with MySQL and five independent departmental workers through Unix domain sockets. Dedicated Linux accounts and IPC groups enforce access boundaries. Nagios, logging, auditing, automation and protected backups support infrastructure operations.
