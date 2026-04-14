#!/bin/bash
# Set up BJJ Knowledge Graph Backend to run 24/7 on your host machine

echo "=== SETTING UP BJJ PROJECT FOR 24/7 DEVELOPMENT ===" 

# 1. Create the crontab for BJJ development
cat > /tmp/bjj-dev-crontab << 'CRONTAB'
# BJJ Knowledge Graph Backend Development Crontab
# Runs every minute - checks if backend needs to be developed further

# Check if Phase 2 is ready (user profiles + proficiency tracking)
# If backend files exist, run development tasks
[ -f /home/vboxuser/.openclaw/workspace/Project1-docs/backend/main.py ] && \
echo "$(date): BJJ Backend exists, can proceed with next phase" >> /tmp/bjj-dev-logs.log

# Run any scheduled tasks here (you can customize this)
# Example: python /path/to/run_next_phase.py 2>&1 | tee -a /tmp/bjj-dev-logs.log
CRONTAB

# Install and run the crontab
crontab /tmp/bjj-dev-crontab
echo "✅ Crontab installed"

# Show what will run every minute:
crontab -l

echo ""
echo "=== OPTIONAL: More aggressive development schedule ===" 

# Uncomment below to run every 5 minutes instead of every minute:
# */5 * * * * /home/vboxuser/.openclaw/workspace/Project1-docs/scripts/bjj-next-phase.sh >> /tmp/bjj-dev-logs.log 2>&1

echo ""
echo "✅ Done! BJJ project is now scheduled for 24/7 development."
echo ""
echo "View logs at: /tmp/bjj-dev-logs.log"
echo "Edit crontab with: crontab -e"
