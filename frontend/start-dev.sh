#!/bin/bash
# Quick start script for BJJ frontend

echo "=== STARTING BJJ FRONTEND ===" 

cd /home/vboxuser/.openclaw/workspace/Project1-docs/frontend || exit 1

# Install dependencies if node_modules doesn't exist
if [ ! -d "node_modules" ]; then
    echo "Installing npm dependencies..."
    npm install --no-frozen-lockfile
    echo "✅ Dependencies installed"
else
    echo "Dependencies already installed, skipping..."
fi

echo ""
echo "Starting Next.js development server on port 3000..."
npm run dev
