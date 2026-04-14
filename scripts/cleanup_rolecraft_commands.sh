#!/bin/bash
# Copy this script to your host and run it
# Or run these commands one by one:

echo "=== STOPPING ROLECRAFT CRON JOBS ===" 

# 1. Remove rolecraft from your user crontab
crontab -l 2>/dev/null | grep -v "rolecraft" | crontab - || echo "(no crontab or empty)"

# 2. Kill any running rolecraft processes
pkill -f "rolecraft" 2>/dev/null || true
ps aux | grep rolecraft && echo "Processes found, killing..." && pkill -9 -f rolecraft || echo "No rolecraft processes found"

# 3. Remove any rolecraft cron files from system directories
rm -f /etc/cron.d/*rolecraft* 2>/dev/null || true
rm -f /etc/crontabs/*rolecraft* 2>/dev/null || true  
rm -f /var/spool/cron/crontabs/*rolecraft* 2>/dev/null || true

# 4. Remove any rolecraft startup scripts if they exist
find /etc/init.d /etc/rc*.d -name "*rolecraft*" -delete 2>/dev/null || true

echo ""
echo "=== CLEANUP COMPLETE ===" 
echo "Remaining cron jobs:"
crontab -l 2>/dev/null || echo "(empty)"
