#!/bin/bash
# AI Employee Silver Tier - Team Demo Script
# Run this to show your project to the team

VAULT="/mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault"
SCRIPTS="$VAULT/watcher_scripts"

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║     🚀 AI Employee Silver Tier - Team Demo               ║"
echo "╠═══════════════════════════════════════════════════════════╣"
echo "║  Running live status check...                            ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# Refresh dashboard
echo "📊 Generating fresh dashboard..."
python3 "$SCRIPTS/team_dashboard.py"
echo ""

# Show dashboard
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║  📋 TEAM DASHBOARD (Screenshot this!)                    ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""
cat "$VAULT/TEAM_DASHBOARD.md" | head -50
echo ""

# Show running services
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║  🔧 RUNNING SERVICES                                      ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""
ps aux | grep -E "gmail_watcher|email-mcp|filesystem_watcher" | grep -v grep
echo ""

# Show recent emails sent
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║  📧 RECENT EMAILS SENT                                    ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""
tail -5 "$VAULT/Logs/activity_log.md" | grep EMAIL_MCP
echo ""

# Show folder structure
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║  📁 WORKFLOW STATUS                                       ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""
echo "Inbox:            $(ls "$VAULT/Inbox"/*.txt 2>/dev/null | wc -l) files"
echo "Needs_Action:     $(ls "$VAULT/Needs_Action"/*.md 2>/dev/null | wc -l) tasks"
echo "Pending_Approval: $(ls "$VAULT/Pending_Approval"/*.md 2>/dev/null | wc -l) items"
echo "Approved:         $(ls "$VAULT/Approved"/*.md 2>/dev/null | wc -l) ready"
echo "Done:             $(ls "$VAULT/Done"/*.md 2>/dev/null | wc -l) completed"
echo ""

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║  💡 DEMO TIPS                                             ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""
echo "1. 📸 Screenshot the dashboard above"
echo "2. 📧 Open Gmail Sent folder to show sent emails"
echo "3. 📁 Show file moving from Inbox → Needs_Action → Done"
echo "4. 🤖 Run: qwen (then ask to draft a reply)"
echo "5. 💼 For LinkedIn demo: See LINKEDIN_AUTO_POST.md"
echo ""
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║  ✅ Ready for team presentation!                          ║"
echo "╚═══════════════════════════════════════════════════════════╝"
