#!/bin/bash

URL="http://localhost/health"
LOG_FILE="/var/log/sentinel_health.log"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" "$URL")
DISK_USAGE=$(df -h / | awk 'NR==2 {gsub(/%/,""); print $5}')

if [ "$HTTP_CODE" -eq 200 ]; then
    echo "[$TIMESTAMP] OK: API healthy (HTTP $HTTP_CODE) | Disk: ${DISK_USAGE}%" >> "$LOG_FILE"
else
    echo "[$TIMESTAMP] ALERT: API unhealthy (HTTP $HTTP_CODE) | Disk: ${DISK_USAGE}%" >> "$LOG_FILE"
fi