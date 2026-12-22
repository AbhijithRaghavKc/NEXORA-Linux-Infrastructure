# Phase 9 – Backup and Recovery

## Objective
Implement secure automated backups of NEXORA application files,
configuration and MySQL database, with recovery verification.

## Backup Storage
- Location: `/srv/nexora/backups`
- Owner: `root:root`
- Directory permissions: `700`
- Backup and checksum permissions: `600`

## Backup Script
Location: `/srv/nexora/scripts/backup_nexora.sh`

The script:
1. Dumps the `nexora_db` MySQL database.
2. Archives application files, department storage, shared files,
   scripts, documentation and systemd service configurations.
3. Creates a compressed backup archive.
4. Generates a SHA-256 checksum.
5. Removes backup archives older than seven days.

## Automated Schedule
Root crontab:

`0 2 * * * /srv/nexora/scripts/backup_nexora.sh >> /var/log/nexora-backup.log 2>&1`

Backups run daily at 02:00.

## Recovery Verification

### Archive Integrity
- Tar archive integrity verified successfully.
- SHA-256 checksum verification passed.

### Database Recovery
Restored the backup into a separate test database.

| Table | Restored Records |
|---|---:|
| employees | 6 |
| users | 6 |
| departments | 5 |

The temporary recovery database was removed after testing.
The production database remained untouched.

### File Recovery
- Extracted the nested application archive into a temporary directory.
- Verified recovery of the Flask portal's `app.py`.
- Verified the extracted directory structure.
- Removed temporary recovery files after testing.

## Result
Automated backups, checksum verification, database restoration
and application file recovery were successfully tested.
