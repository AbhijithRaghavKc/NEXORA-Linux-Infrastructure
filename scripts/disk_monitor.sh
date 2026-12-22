#!/bin/bash

# NEXORA Disk Usage Monitor

WARNING=80
CRITICAL=90
STATUS=0

echo "======================================"
echo "        NEXORA DISK MONITOR"
echo "======================================"
echo "Date: $(date)"
echo

while read -r USAGE MOUNT; do
    PERCENT=${USAGE%\%}

    if [ "$PERCENT" -ge "$CRITICAL" ]; then
        echo "[CRITICAL] $MOUNT - ${PERCENT}% used"
        STATUS=2
    elif [ "$PERCENT" -ge "$WARNING" ]; then
        echo "[WARNING]  $MOUNT - ${PERCENT}% used"
        if [ "$STATUS" -lt 1 ]; then
            STATUS=1
        fi
    else
        echo "[OK]       $MOUNT - ${PERCENT}% used"
    fi
done < <(df -P -x tmpfs -x devtmpfs -x efivarfs | awk 'NR>1 {print $5, $6}')

echo
echo "======================================"

case "$STATUS" in
    0) echo "RESULT: ALL FILESYSTEMS HEALTHY" ;;
    1) echo "RESULT: DISK WARNING" ;;
    2) echo "RESULT: CRITICAL DISK USAGE" ;;
esac

echo "======================================"

exit "$STATUS"
