#!/bin/bash
# Clean up rolecraft cron jobs

echo "=== STOPPING ROLECRAFT CRON JOBS ===" 

# Remove from user crontab
crontab -l 2>/dev/null | grep -v "rolecraft" > /tmp/crontab.new || true
if [ -s /tmp/crontab.new ]; then
    crontab /tmp/crontab.new 2>/dev/null
    echo "✅ Removed rolecraft from user crontab"
else
    echo "✅ User crontab was empty or already cleaned"
fi

# Kill any rolecraft processes
pkill -f "rolecraft" 2>/dev/null || true
echo "✅ Killed any running rolecraft processes"

# Remove rolecraft cron files from system directories
for dir in /etc/cron.d /etc/crontabs /var/spool/cron/crontabs; do
    if [ -d "$dir" ]; then
        find "$dir" -name "*rolecraft*" -delete 2>/dev/null || true
    fi
done

# List remaining cron jobs
echo ""
echo "=== REMAINING CRON JOBS ===" 
crontab -l 2>/dev/null || echo "(no crontab)"
ls /etc/cron.d/ 2>/dev/null | head -5 || echo "(no system cron files)"

echo ""
echo "=== CLEANUP COMPLETE ==="
