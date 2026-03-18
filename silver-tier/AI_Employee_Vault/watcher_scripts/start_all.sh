#!/bin/bash
# AI Employee Silver Tier - Startup Script

echo "Starting AI Employee Silver Tier..."
VAULT="/mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault"
SCRIPTS="$VAULT/watcher_scripts"

source $SCRIPTS/.venv/bin/activate

echo "Starting Filesystem Watcher..."
python $SCRIPTS/filesystem_watcher.py &
echo "Filesystem PID: $!"

echo "Starting Gmail Watcher..."
python $SCRIPTS/gmail_watcher.py &
echo "Gmail PID: $!"

echo "Starting Email MCP Server..."
node $VAULT/mcp-servers/email-mcp/index.js &
echo "Email MCP PID: $!"

echo ""
echo "All services running!"
echo "Now start Qwen in another terminal:"
echo "cd $VAULT && qwen"
echo ""
echo "Press Ctrl+C to stop all services"

wait
