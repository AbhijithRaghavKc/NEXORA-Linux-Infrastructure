# Phase 7 – Logging, Auditing and Monitoring

## 1. Objective
Implement system logging, security auditing, log rotation and infrastructure monitoring for the NEXORA environment.

## 2. System Logging

### systemd-journald
- Verified systemd-journald is active.
- Used journalctl to inspect system events and service activity.

Command:
journalctl -n 15 --no-pager

### rsyslog
- Verified rsyslog is active.
- Inspected system logs under /var/log/.

## 3. Log Rotation

Verified logrotate configuration and scheduling.

- logrotate.timer is enabled and active.
- Log rotation is scheduled daily.
- Existing rotated log files were inspected.
- Debug configuration test completed without errors.

Commands:
systemctl status logrotate.timer --no-pager
systemctl list-timers --all | grep -i logrotate
sudo logrotate -d /etc/logrotate.conf

## 4. Security Auditing with auditd

Verified auditd is active and enabled.

Audit rules configured in:
/etc/audit/rules.d/nexora-security.rules

Monitored:
- User account changes (/etc/passwd)
- Group changes (/etc/group)
- Password database changes (/etc/shadow)
- Group password database changes (/etc/gshadow)
- systemd service configuration changes
- SSH configuration changes

Rules loaded using:
sudo augenrules --load
sudo auditctl -l

A harmless metadata-change test against /etc/passwd generated an audit event.

Verified using:
sudo ausearch -k identity_changes -ts recent -i

Audit status reported zero lost events during verification.

## 5. Infrastructure Monitoring with Nagios

Verified Nagios Core 4.4.14 is installed, enabled and running.

Created:
/etc/nagios/objects/nexora.cfg

Registered the configuration in:
/etc/nagios/nagios.cfg

### NEXORA Monitoring Checks

| Component | Monitoring |
|---|---|
| NEXORA Portal | HTTP availability through Nginx |
| Nginx | Process monitoring |
| Gunicorn | Process monitoring |
| MySQL | Process monitoring |
| HR Worker | Individual worker process |
| Finance Worker | Individual worker process |
| Operations Worker | Individual worker process |
| Management Worker | Individual worker process |
| IT Worker | Individual worker process |

The five department workers are monitored individually using their script paths.

### Configuration Validation

Nagios configuration validation completed successfully:
- 17 services checked.
- 26 commands checked.
- 0 warnings.
- 0 errors.

Nagios restarted successfully and remained active.

### Monitoring Results

All nine NEXORA-specific checks completed successfully.

| Check | Result |
|---|---|
| NEXORA Portal | OK |
| Nginx Process | OK |
| Gunicorn Process | OK |
| MySQL Process | OK |
| HR Worker | OK |
| Finance Worker | OK |
| Operations Worker | OK |
| Management Worker | OK |
| IT Worker | OK |

All nine checks reported current_state=0 (OK) in:
/var/spool/nagios/status.dat

## 6. Outcome

Phase 7 established:
- System and application log inspection.
- Security-sensitive file auditing.
- Automatic daily log rotation.
- Nagios infrastructure monitoring.
- Individual monitoring of all five department workers.
- HTTP availability monitoring for the NEXORA portal.

## 7. Verification Summary

| Component | Status |
|---|---|
| systemd-journald | Verified |
| rsyslog | Active |
| auditd | Active and tested |
| logrotate | Scheduled and verified |
| Nagios Core | Active |
| NEXORA monitoring checks | 9/9 OK |
