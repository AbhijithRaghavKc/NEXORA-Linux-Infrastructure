#!/bin/bash

# NEXORA Automated Backup Script

set -euo pipefail

BACKUP_DIR="/srv/nexora/backups"
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
TEMP_DIR=$(mktemp -d "$BACKUP_DIR/temp.XXXXXX")
BACKUP_FILE="$BACKUP_DIR/nexora-backup-$TIMESTAMP.tar.gz"

cleanup() {
    rm -rf "$TEMP_DIR"
}

trap cleanup EXIT

echo "======================================"
echo "       NEXORA BACKUP PROCESS"
echo "======================================"
echo "Date: $(date)"
echo

echo "[1/3] Backing up MySQL database..."

mysqldump --single-transaction --routines --triggers nexora_db \
    > "$TEMP_DIR/nexora_db.sql"

echo "[2/3] Archiving NEXORA application and configuration files..."

tar --wildcards -czf "$TEMP_DIR/nexora-files.tar.gz" \
    -C / \
    srv/nexora/applications \
    srv/nexora/departments \
    srv/nexora/shared \
    srv/nexora/scripts \
    srv/nexora/documentation \
    srv/nexora/README.md \
    etc/nginx \
    etc/systemd/system/nexora-fin-worker.service \
    etc/systemd/system/nexora-gunicorn.service \
    etc/systemd/system/nexora-hr-worker.service \
    etc/systemd/system/nexora-it-worker.service \
    etc/systemd/system/nexora-management-worker.service \
    etc/systemd/system/nexora-ops-worker.service

echo "[3/3] Creating compressed backup..."

tar -czf "$BACKUP_FILE" -C "$TEMP_DIR" .

chmod 600 "$BACKUP_FILE"

sha256sum "$BACKUP_FILE" > "$BACKUP_FILE.sha256"
chmod 600 "$BACKUP_FILE.sha256"

# Remove backup archives and checksums older than 7 days
find "$BACKUP_DIR" -maxdepth 1 -type f \
    \( -name 'nexora-backup-*.tar.gz' -o -name 'nexora-backup-*.tar.gz.sha256' \) \
    -mmin +10080 -delete


echo
echo "Backup completed successfully!"
echo "Backup: $BACKUP_FILE"
echo "Checksum: $BACKUP_FILE.sha256"
echo "Size: $(du -h "$BACKUP_FILE" | cut -f1)"
echo "======================================"
