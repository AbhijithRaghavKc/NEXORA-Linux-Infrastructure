# Phase 5 – Enterprise Web Infrastructure

## 1. Overview

Phase 5 focused on building an enterprise-style departmental document management system for the NEXORA Linux infrastructure project.

The objective was to integrate a Flask-based web portal with isolated departmental document workers, allowing authorised employees to upload, download and view department-specific documents.

The implementation demonstrates Linux service management, Unix domain socket communication, user and group permissions, application-level access control and systemd service hardening.

Operating System: AlmaLinux 9.8
Hostname: linux-lab01
Architecture: ARM64 (aarch64)
Environment: Oracle VirtualBox

## 2. Enterprise Architecture

The NEXORA application follows a departmental worker architecture.

The main components are:

- Flask web application.
- Gunicorn application server.
- Nginx reverse proxy.
- Five independent departmental worker services.
- Dedicated Linux worker accounts.
- Unix domain sockets for inter-process communication.
- Separate departmental document storage directories.

Application request flow:

Browser
   |
   v
Nginx (HTTP)
   |
   v
Gunicorn
   |
   v
Flask Application
   |
   v
Departmental Unix Socket
   |
   v
Department Worker
   |
   v
Department Document Storage

Gunicorn communicates with the Flask application, while the Flask application communicates with the appropriate departmental worker through Unix domain sockets.

## 3. Department Integration

Five departments were integrated into the document management portal.

| Department | Worker Service |
|---|---|
| HR | nexora-hr-worker |
| Finance | nexora-fin-worker |
| Operations | nexora-ops-worker |
| Management | nexora-management-worker |
| IT | nexora-it-worker |

Each department has an independent worker service and dedicated document storage.

This architecture separates departmental document operations rather than allowing the web application to directly access every department's files.

## 4. Linux User and Group Management

Dedicated Linux worker accounts and IPC groups were used to separate departmental services.

The Finance worker configuration included:

- Group: nexora_fin_ipc
- Worker account: nexora_fin_worker

The nexora_service account was added to the relevant departmental IPC groups to allow controlled communication with the workers.

User and group information was inspected using:

getent group nexora_fin_ipc
getent passwd nexora_fin_worker
id nexora_service

This verified the configured identities and group memberships.

The same departmental isolation model was applied across the five workers.

## 5. Unix Domain Socket Communication

Unix domain sockets were implemented for communication between the Flask application and departmental workers.

Example Finance socket:

/run/nexora-finance/worker.sock

Example HR socket:

/run/nexora-hr/worker.sock

The Flask application sends requests to the appropriate departmental socket.

Workers validate the connecting process identity using peer credentials, restricting requests to the authorised NEXORA service account.

This provides local inter-process communication without exposing the worker interfaces as network services.

## 6. Departmental Worker Functionality

Each worker handles document operations for its assigned department.

Implemented operations include:

- Listing departmental documents.
- Uploading documents.
- Downloading documents.
- Validating filenames.
- Enforcing maximum upload sizes.
- Preventing accidental file overwrites.
- Restricting file access to the relevant department.

Secure file-handling measures include:

- O_NOFOLLOW when opening files.
- Temporary files during uploads.
- Hard-link-based no-overwrite handling.
- Request size and timeout limits.
- Filename validation.

These controls help reduce common file-handling risks.

## 7. Systemd Service Management

Each departmental worker runs as an independent systemd service.

The services include:

- nexora-hr-worker.service
- nexora-fin-worker.service
- nexora-ops-worker.service
- nexora-management-worker.service
- nexora-it-worker.service

Worker services were configured to run under their dedicated Linux accounts.

Systemd service hardening included:

- NoNewPrivileges=yes
- PrivateTmp=yes
- ProtectSystem=strict
- ProtectHome=yes
- ProtectKernelTunables=yes
- ProtectKernelModules=yes
- ProtectControlGroups=yes
- RestrictAddressFamilies=AF_UNIX
- RestrictSUIDSGID=yes
- Restricted ReadWritePaths

The services were checked using systemctl.

Example:

sudo systemctl status nexora-fin-worker

The departmental workers were verified as running.

## 8. Flask Portal Integration

The Flask application is located at:

/srv/nexora/applications/portal

The application communicates with departmental workers through their Unix domain sockets.

The application uses a MySQL database connection configured through environment variables.

The portal provides a web interface for departmental document management.

Implemented functionality includes:

- Department selection.
- Department-specific document listing.
- Document upload.
- Document download.
- Dynamic departmental API routing.
- IT Admin department switching.

## 9. Authentication and Access Control

Application-level access controls were implemented to protect departmental documents.

The application checks the authenticated user session before allowing document operations.

Access is restricted according to the user's department.

The IT Admin role can switch between the five departments.

Other users are restricted to their authorised department.

Cross-department document access is blocked by the application access-control logic.

This provides an additional access-control layer alongside Linux users, groups and filesystem permissions.

## 10. Nginx and Gunicorn Integration

Nginx acts as the web-facing reverse proxy.

The request flow is:

Browser → Nginx → Gunicorn → Flask

Gunicorn listens on localhost port 5000.

Nginx forwards incoming HTTP requests to the application server.

The local Gunicorn listener keeps the Flask application server separate from direct external network access.

Local HTTP verification:

curl -I http://127.0.0.1/

Result:

HTTP/1.1 200 OK
Server: nginx/1.20.1

This confirmed that the Nginx web entry point was responding successfully.

## 11. Functional Testing and Verification

The departmental document management system was tested across all five departments.

Testing included:

- Departmental document listing.
- Document uploads.
- Document downloads.
- Duplicate upload protection.
- Department-specific access controls.
- Cross-department access prevention.
- IT Admin department switching.
- Worker service status verification.
- Browser-based portal testing.

The Finance worker was also tested through its Unix socket using the authorised NEXORA service account.

A successful upload was verified, and a repeated upload of an existing filename was rejected.

All five departmental integrations were verified through the portal.

## 12. Git Version Control and Publication

The Phase 5 implementation was committed and pushed to GitHub.

Repository:

https://github.com/AbhijithRaghavKc/NEXORA-Linux-Infrastructure

Branch: main

Commit:

d36ead1

Commit message:

Complete Phase 5: Enterprise Web Infrastructure

The implementation included updates to:

- Flask application.
- Dashboard template.
- Documents template.
- Frontend JavaScript.
- Frontend CSS.
- Git ignore configuration.

The Git repository was successfully synchronised with the remote main branch.

## 13. Skills and Concepts Practised

- Flask application integration.
- Nginx reverse proxy configuration.
- Gunicorn application serving.
- Linux user and group management.
- Unix domain socket communication.
- Inter-process communication.
- Peer credential validation.
- Systemd service administration.
- Systemd service hardening.
- Departmental filesystem isolation.
- Application-level access control.
- Secure file upload and download.
- Python socket programming.
- MySQL application connectivity.
- Git version control.
- GitHub repository management.
- Functional and security testing.

## 14. Phase 5 Outcome

Phase 5 successfully integrated the NEXORA web portal with five independent departmental document workers.

The completed system supports:

- Department-specific document management.
- Independent worker services.
- Unix domain socket communication.
- Dedicated Linux service identities.
- Controlled departmental access.
- Secure document upload and download.
- IT Admin department switching.
- Hardened systemd worker services.
- Nginx and Gunicorn integration.

All five departmental integrations were tested successfully.

Phase Status: Implementation, functional testing, documentation and GitHub publication completed.


Next Phase: Security Hardening.
