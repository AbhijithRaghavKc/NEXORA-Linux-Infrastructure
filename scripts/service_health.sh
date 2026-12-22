#!/bin/bash

# NEXORA Service Health Checker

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

echo "======================================"
echo "       NEXORA SERVICE HEALTH CHECK"
echo "======================================"
echo "Date: $(date)"
echo

FAILED=0

for SERVICE in "${SERVICES[@]}"; do
    if systemctl is-active --quiet "$SERVICE"; then
        echo "[OK]     $SERVICE - RUNNING"
    else
        echo "[FAILED] $SERVICE - NOT RUNNING"
        FAILED=1
    fi
done

echo
echo "======================================"

if [ "$FAILED" -eq 0 ]; then
    echo "RESULT: ALL SERVICES RUNNING"
else
    echo "RESULT: ONE OR MORE SERVICES FAILED"
fi

echo "======================================"

exit "$FAILED"
