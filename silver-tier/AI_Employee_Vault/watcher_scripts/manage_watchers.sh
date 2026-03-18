#!/bin/bash
# Watcher Manager - Start/Stop/Status all watchers in fork mode

VAULT="/mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault"
SCRIPTS="$VAULT/watcher_scripts"
PIDDIR="$SCRIPTS/.pids"

mkdir -p "$PIDDIR"

source "$SCRIPTS/.venv/bin/activate"

start_watcher() {
    local name=$1
    local script=$2
    
    if [ -f "$PIDDIR/$name.pid" ]; then
        old_pid=$(cat "$PIDDIR/$name.pid")
        if kill -0 $old_pid 2>/dev/null; then
            echo "⚠️  $name already running (PID: $old_pid)"
            return 0
        fi
    fi
    
    echo "🚀 Starting $name..."
    python "$SCRIPTS/$script" --fork &
    echo $! > "$PIDDIR/$name.pid"
    sleep 1
    
    if [ -f "$PIDDIR/$name.pid" ]; then
        new_pid=$(cat "$PIDDIR/$name.pid")
        if kill -0 $new_pid 2>/dev/null; then
            echo "✅ $name started (PID: $new_pid)"
        fi
    fi
}

stop_watcher() {
    local name=$1
    
    if [ -f "$PIDDIR/$name.pid" ]; then
        pid=$(cat "$PIDDIR/$name.pid")
        if kill -0 $pid 2>/dev/null; then
            echo "🛑 Stopping $name (PID: $pid)..."
            kill $pid
            sleep 1
            if kill -0 $pid 2>/dev/null; then
                kill -9 $pid
            fi
            rm -f "$PIDDIR/$name.pid"
            echo "✅ $name stopped"
        else
            echo "⚠️  $name not running"
            rm -f "$PIDDIR/$name.pid"
        fi
    else
        echo "⚠️  No PID file for $name"
    fi
}

status_watcher() {
    local name=$1
    local script=$2
    
    if [ -f "$PIDDIR/$name.pid" ]; then
        pid=$(cat "$PIDDIR/$name.pid")
        if kill -0 $pid 2>/dev/null; then
            echo "🟢 $name: running (PID: $pid)"
            return 0
        else
            echo "🔴 $name: stopped (stale PID file)"
            rm -f "$PIDDIR/$name.pid"
            return 1
        fi
    else
        echo "🔴 $name: not running"
        return 1
    fi
}

case "$1" in
    start)
        if [ -n "$2" ]; then
            case "$2" in
                filesystem) start_watcher "filesystem" "filesystem_watcher.py" ;;
                gmail) start_watcher "gmail" "gmail_watcher.py" ;;
                whatsapp) start_watcher "whatsapp" "whatsapp_watcher.py" ;;
                linkedin) start_watcher "linkedin" "linkedin_poster.py" ;;
                *) echo "Unknown watcher: $2" ;;
            esac
        else
            start_watcher "filesystem" "filesystem_watcher.py"
            start_watcher "gmail" "gmail_watcher.py"
            start_watcher "email-mcp" "email-mcp/index.js"
            echo ""
            echo "✅ All watchers started!"
        fi
        ;;
    
    stop)
        if [ -n "$2" ]; then
            case "$2" in
                filesystem) stop_watcher "filesystem" ;;
                gmail) stop_watcher "gmail" ;;
                whatsapp) stop_watcher "whatsapp" ;;
                linkedin) stop_watcher "linkedin" ;;
                email-mcp) pkill -f "email-mcp/index.js" && echo "✅ Email MCP stopped" ;;
                *) echo "Unknown watcher: $2" ;;
            esac
        else
            stop_watcher "filesystem"
            stop_watcher "gmail"
            stop_watcher "whatsapp"
            stop_watcher "linkedin"
            pkill -f "email-mcp/index.js" && echo "✅ Email MCP stopped"
            rm -f "$PIDDIR"/*.pid
            echo ""
            echo "✅ All watchers stopped!"
        fi
        ;;
    
    status)
        status_watcher "filesystem" "filesystem_watcher.py"
        status_watcher "gmail" "gmail_watcher.py"
        status_watcher "whatsapp" "whatsapp_watcher.py"
        status_watcher "linkedin" "linkedin_poster.py"
        pgrep -f "email-mcp/index.js" > /dev/null && echo "🟢 Email MCP: running" || echo "🔴 Email MCP: stopped"
        ;;
    
    restart)
        $0 stop
        sleep 2
        $0 start
        ;;
    
    *)
        echo "Usage: $0 {start|stop|status|restart} [watcher_name]"
        echo ""
        echo "Watchers:"
        echo "  filesystem  - Filesystem Watcher"
        echo "  gmail       - Gmail Watcher"
        echo "  whatsapp    - WhatsApp Watcher"
        echo "  linkedin    - LinkedIn Poster"
        echo "  email-mcp   - Email MCP Server"
        echo ""
        echo "Examples:"
        echo "  $0 start              # Start all watchers"
        echo "  $0 stop gmail         # Stop only Gmail watcher"
        echo "  $0 status             # Show all watcher status"
        ;;
esac
