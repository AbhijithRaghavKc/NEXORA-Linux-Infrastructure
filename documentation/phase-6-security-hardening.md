# Phase 6 – Security Hardening

## 1. Overview

Phase 6 focuses on strengthening the security of the NEXORA Linux infrastructure through SSH hardening, firewall configuration, security auditing and service verification.

The objective was to reduce unnecessary network exposure while preserving the existing NEXORA application and supporting infrastructure.

## 2. SSH Security Hardening

The SSH server was hardened using:

`/etc/ssh/sshd_config.d/00-nexora-security.conf`

Security settings:

| Setting | Configuration |
|---|---|
| PermitRootLogin | no |
| PasswordAuthentication | no |
| PubkeyAuthentication | yes |
| KbdInteractiveAuthentication | no |
| MaxAuthTries | 3 |
| X11Forwarding | no |

Validation:
- SSH configuration syntax checked using `sshd -t`.
- Effective configuration verified using `sshd -T`.
- SSH service successfully reloaded.
- Public-key authentication tested successfully from the Mac host.
- Password-based SSH authentication tested and rejected.

Result: SSH access is restricted to public-key authentication, with root login and X11 forwarding disabled.

## 3. Firewall Security Hardening

The firewalld service was retained and configured to reduce unnecessary network exposure.

### 3.1 Retained public-zone services

The following services remain enabled:

- SSH
- HTTP
- OpenVPN
- High Availability
- DHCPv6 Client

These services were retained to preserve existing infrastructure and functionality.

### 3.2 Restricted service access

Access to selected services and ports was restricted to the VirtualBox host-only subnet:

`192.168.56.0/24`

| Service | Protocol | Port | Access |
|---|---|---:|---|
| Squid Proxy | TCP | 3128 | Host-only subnet |
| Cockpit | TCP | 9090 | Host-only subnet |
| Samba | TCP | 139 | Host-only subnet |
| Samba | TCP | 445 | Host-only subnet |
| Apache HTTP Server | TCP | 8085 | Host-only subnet |
| Remote Syslog | UDP | 514 | Host-only subnet |

Rich rules were configured in both runtime and permanent firewall configurations.

### 3.3 Removed unnecessary broad access

The following unrestricted firewall entries were removed:

- TCP port range 40000–40010
- TCP port 3128
- UDP port 514
- TCP port 8085
- General Samba service access
- General Cockpit service access

The corresponding services were preserved.

### 3.4 Firewall validation

- Runtime and permanent rules checked.
- Host-only access to Cockpit tested successfully.
- Host-only access to Samba TCP port 445 tested successfully.
- Firewall configuration validated using `firewall-cmd --check-config`.

Result: Firewall configuration is valid, with selected services restricted to the host-only subnet. Other retained public-zone services remain subject to their existing firewall rules and require separate exposure review.

## 4. Security Auditing

The Linux Audit subsystem was configured to monitor important system configuration changes.

### 4.1 Audit service

- Service: `auditd`
- Status: Active
- Startup: Enabled
- Log file: `/var/log/audit/audit.log`

### 4.2 Persistent audit rules

Created:

`/etc/audit/rules.d/nexora-security.rules`

The rules monitor changes to:

| Path | Audit key | Purpose |
|---|---|---|
| `/etc/passwd` | identity_changes | User account changes |
| `/etc/group` | identity_changes | Group changes |
| `/etc/shadow` | identity_changes | Password database changes |
| `/etc/gshadow` | identity_changes | Group security changes |
| `/etc/systemd/system/` | service_changes | Systemd service configuration changes |
| `/etc/ssh/sshd_config` | ssh_config_changes | SSH configuration changes |
| `/etc/ssh/sshd_config.d/` | ssh_config_changes | SSH drop-in configuration changes |

### 4.3 Audit testing

- Rules loaded using `augenrules --load`.
- Active rules verified using `auditctl -l`.
- A harmless metadata operation on `/etc/passwd` was performed to test monitoring.
- The resulting event was successfully retrieved using `ausearch`.
- Audit status showed zero lost events.

Result: Persistent audit rules are configured and the identity-change monitoring test succeeded.

## 5. SELinux Status and Recovery

SELinux activation was attempted as part of the security-hardening phase.

The configuration was changed to permissive mode and an automatic filesystem relabel was requested.

Following reboot, the virtual machine entered a repeated reboot loop and did not complete normal startup.

### Recovery

The system was recovered by temporarily adding `selinux=0` to the kernel boot parameters through GRUB.

After successful recovery:

- `/etc/selinux/config` was restored to `SELINUX=disabled`.
- The temporary `/.autorelabel` marker was removed.
- The system was rebooted and verified operational.
- No permanent GRUB boot-parameter change was made.

The exact cause of the boot failure was not conclusively diagnosed.

**Current status:** SELinux remains disabled. SELinux activation and policy validation are deferred and must be addressed in a separate controlled maintenance exercise.

## 6. NEXORA Service Verification

The following services were verified as active and enabled:

| Service | Active | Enabled |
|---|---|---|
| nginx | Yes | Yes |
| nexora-gunicorn | Yes | Yes |
| nexora-hr-worker | Yes | Yes |
| nexora-fin-worker | Yes | Yes |
| nexora-ops-worker | Yes | Yes |
| nexora-management-worker | Yes | Yes |
| nexora-it-worker | Yes | Yes |
| auditd | Yes | Yes |
| firewalld | Yes | Yes |
| sshd | Yes | Yes |

All listed services successfully passed the final status checks.

## 7. Phase 6 Outcome

### Completed
- SSH authentication hardening
- Firewall access restrictions
- Removal of unnecessary broad firewall access
- Persistent audit rules
- Audit event testing
- NEXORA service health and startup verification
- Firewall configuration validation

### Deferred
- SELinux activation and policy validation

### Phase Status

Core SSH, firewall and auditing controls have been implemented and verified. SELinux activation remains deferred following the boot failure encountered during the relabel attempt.

### Next Phase

Phase 7 – Logging, Auditing and Monitoring.
