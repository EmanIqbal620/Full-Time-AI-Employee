#!/bin/bash
# run_workflow.sh - Easy workflow launcher

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
    echo -e "${GREEN}✓ Virtual environment activated${NC}"
else
    echo -e "${RED}✗ Virtual environment not found${NC}"
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -q watchdog rich
    echo -e "${GREEN}✓ Virtual environment created${NC}"
fi

VAULT_PATH="${1:-./AI_Employee_Vault}"
WATCH_PATH="${2:-./file_drop}"

echo -e "${BLUE}"
echo "╔═══════════════════════════════════════════╗"
echo "║     AI Employee Workflow System           ║"
echo "╠═══════════════════════════════════════════╣"
echo "║  Tiers: Inbox → Watcher → Processor → Done║"
echo "╚═══════════════════════════════════════════╝"
echo -e "${NC}"

echo ""
echo -e "${YELLOW}Vault Path:${NC} $VAULT_PATH"
echo -e "${YELLOW}Watch Path:${NC} $WATCH_PATH"
echo ""

# Function to show status
show_status() {
    echo -e "${BLUE}=== Workflow Status ===${NC}"
    python workflow_processor.py "$VAULT_PATH" --status 2>/dev/null
    echo ""
}

# Check if running in continuous mode
if [ "$1" == "--continuous" ] || [ "$1" == "-c" ]; then
    echo -e "${GREEN}Starting continuous workflow...${NC}"
    echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
    echo ""
    
    # Start watcher in background
    echo -e "${BLUE}[Watcher] Starting...${NC}"
    python watchers/filesystem_watcher.py "$VAULT_PATH" "$WATCH_PATH" &
    WATCHER_PID=$!
    
    # Start processor in foreground
    echo -e "${BLUE}[Processor] Starting...${NC}"
    trap "kill $WATCHER_PID 2>/dev/null; exit" INT TERM
    
    python workflow_processor.py "$VAULT_PATH" --continuous --interval 10
    
    # Cleanup
    kill $WATCHER_PID 2>/dev/null || true
else
    # Single cycle mode
    echo -e "${GREEN}Running single workflow cycle...${NC}"
    echo ""
    
    # Show initial status
    show_status
    
    # Run processor
    echo -e "${BLUE}[Processor] Running cycle...${NC}"
    python workflow_processor.py "$VAULT_PATH"
    
    # Show final status
    echo ""
    show_status
    
    echo -e "${GREEN}✓ Workflow cycle complete${NC}"
fi
