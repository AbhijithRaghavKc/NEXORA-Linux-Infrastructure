#!/bin/bash

# NEXORA System Health Report

REPORT_DIR="/srv/nexora/reports"
REPORT_FILE="$REPORT_DIR/health-report-$(date +%Y%m%d-%H%M%S).txt"

SERVICES=(
    nginx
    nexora-gunicorn
    mysqld
    nexora-hr-worker
    nexora-fin-worker
    nexora-ops-worker
    nexora-management-worker
    nexora-it-worker
)

{
    echo "======================================"
    echo "       NEXORA SYSTEM HEALTH REPORT"
    echo "======================================"
    echo "Hostname: $(hostname)"
    echo "Date: $(date)"
    echo

    echo "----- SYSTEM UPTIME -----"
    uptime
    echo

    echo "----- MEMORY USAGE -----"
    free -h
    echo

    echo "----- DISK USAGE -----"
    df -h -x tmpfs -x devtmpfs -x efivarfs
    echo

    echo "----- NEXORA SERVICE STATUS -----"

    for SERVICE in "${SERVICES[@]}"; do
        if systemctl is-active --quiet "$SERVICE"; then
            echo "[OK] $SERVICE - RUNNING"
        else
            echo "[FAILED] $SERVICE - NOT RUNNING"
        fi
    done

    echo
    echo "======================================"
    echo "Report generated successfully."
    echo "======================================"

} | tee "$REPORT_FILE"

echo
echo "Saved report: $REPORT_FILE"
