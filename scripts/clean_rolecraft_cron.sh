#!/bin/bash
# Script to stop and delete rolecraft cron jobs
# Run this manually on the host machine

echo "=== Stopping Rolecraft Cron Jobs ===" 

# 1. Remove any rolecraft crontabs for current user
if crontab -l 2>/dev/null | grep -q rolecraft; then
    echo "Removing rolecraft entries from user crontab..."
    crontab -l | grep -v rolecraft | crontab -
    echo "✅ User crontab cleaned"
else
    echo "(No rolecraft entries in user crontab)"
fi

# 2. Remove any rolecraft cron files in system directories
for dir in /etc/cron.d /etc/crontabs /var/spool/cron/crontabs; do
    if [ -d "$dir" ]; then
        echo "Checking $dir..."
        for file in "$dir"/*rolecraft* "$dir"/rolecraft*; do
            if [ -e "$file" ]; then
                echo "Removing: $file"
                rm -f "$file"
            fi
        done
    fi
done

# 3. Kill any running rolecraft processes
echo "Killing any rolecraft processes..."
pkill -f "rolecraft" 2>/dev/null || true
pkill -f "cronjob*rolecraft*" 2>/dev/null || true

# 4. List remaining cron jobs to confirm cleanup
echo ""
echo "=== Remaining Cron Jobs ===" 
crontab -l 2>/dev/null || echo "(empty)"
ls /etc/cron.d/ 2>/dev/null | head -20 || echo "(no system cron files listed)"

echo ""
echo "=== Cleanup Complete ==="
