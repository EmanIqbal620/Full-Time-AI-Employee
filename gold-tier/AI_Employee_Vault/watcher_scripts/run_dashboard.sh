#!/bin/bash
# Quick start for the professional dashboard

VAULT="/mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault"

echo "Starting AI Employee Vault Dashboard..."
echo ""

cd "$VAULT" && source watcher_scripts/.venv/bin/activate && python watcher_scripts/dashboard.py
