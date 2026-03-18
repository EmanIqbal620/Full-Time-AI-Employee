#!/bin/bash
# demo_workflow.sh - Complete workflow demonstration
# Shows: file_drop → Inbox → Needs_Action → Qwen processes → Done → Dashboard

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
NC='\033[0m'

VAULT="./AI_Employee_Vault"
FILE_DROP="./file_drop"

echo -e "${CYAN}"
echo "╔═══════════════════════════════════════════════════════╗"
echo "║     AI Employee - Complete Workflow Demo              ║"
echo "╠═══════════════════════════════════════════════════════╣"
echo "║  file_drop → Inbox → Needs_Action → Qwen → Done      ║"
echo "╚═══════════════════════════════════════════════════════╝"
echo -e "${NC}"

# Step 1: Create test file
echo -e "${YELLOW}Step 1: Creating test file in file_drop/...${NC}"
TASK_FILE="$FILE_DROP/demo_task_$(date +%H%M%S).txt"
echo "Please review this document and create a summary with key points and action items." > "$TASK_FILE"
echo -e "${GREEN}✓ Created: $TASK_FILE${NC}"
echo ""

# Step 2: Run watcher to detect file
echo -e "${YELLOW}Step 2: Running Watcher (detects file, copies to Inbox)...${NC}"
source venv/bin/activate
timeout 5 python watchers/filesystem_watcher.py "$VAULT" "$FILE_DROP" 2>&1 | grep -E "(detected|Copied|Created|Registered)" || true
echo -e "${GREEN}✓ Watcher completed${NC}"
echo ""

# Step 3: Check Inbox
echo -e "${YELLOW}Step 3: Checking Inbox folder...${NC}"
if ls "$VAULT/Inbox/"*.txt 1>/dev/null 2>&1; then
    echo -e "${GREEN}✓ File copied to Inbox:${NC}"
    ls -la "$VAULT/Inbox/"*.txt 2>/dev/null | tail -1
else
    echo -e "${YELLOW}Inbox files:${NC}"
    ls -la "$VAULT/Inbox/" 2>/dev/null | tail -5
fi
echo ""

# Step 4: Check Needs_Action
echo -e "${YELLOW}Step 4: Checking Needs_Action folder (action files)...${NC}"
if ls "$VAULT/Needs_Action/"*.md 1>/dev/null 2>&1; then
    echo -e "${GREEN}✓ Action file created:${NC}"
    ls -lt "$VAULT/Needs_Action/"*.md 2>/dev/null | head -1
else
    echo -e "${RED}✗ No action files found${NC}"
fi
echo ""

# Step 5: Run Qwen Processor
echo -e "${YELLOW}Step 5: Running Qwen Code Processor...${NC}"
echo -e "${CYAN}(This may take 30-60 seconds per task)${NC}"
echo ""
python workflow_processor.py "$VAULT" 2>&1 | tail -20
echo -e "${GREEN}✓ Processor completed${NC}"
echo ""

# Step 6: Check Done folder
echo -e "${YELLOW}Step 6: Checking Done folder...${NC}"
if ls "$VAULT/Done/"*.md 1>/dev/null 2>&1; then
    echo -e "${GREEN}✓ Completed tasks:${NC}"
    ls -lt "$VAULT/Done/"*.md 2>/dev/null | head -3
else
    echo -e "${YELLOW}No completed tasks yet${NC}"
fi
echo ""

# Step 7: View Dashboard
echo -e "${YELLOW}Step 7: Viewing Dashboard...${NC}"
echo -e "${CYAN}─────────────────────────────────────${NC}"
if [ -f "$VAULT/Dashboard.md" ]; then
    head -30 "$VAULT/Dashboard.md"
else
    echo -e "${RED}Dashboard not found${NC}"
fi
echo -e "${CYAN}─────────────────────────────────────${NC}"
echo ""

# Step 8: Workflow Status
echo -e "${YELLOW}Step 8: Workflow State Summary...${NC}"
python workflow_processor.py "$VAULT" --status 2>&1 | grep -A 20 '"statistics"' || true
echo ""

echo -e "${GREEN}╔═══════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║     ✓ Workflow Demo Complete!                        ║${NC}"
echo -e "${GREEN}╚═══════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${CYAN}Summary:${NC}"
echo "  1. File created in file_drop/"
echo "  2. Watcher copied to Inbox/"
echo "  3. Action file created in Needs_Action/"
echo "  4. Qwen processed the task"
echo "  5. Task moved to Done/"
echo "  6. Dashboard updated"
echo ""
