#!/usr/bin/env python3
"""
Watcher Status TUI - Shows all running watchers with their status
"""

import subprocess
import psutil
import os
from pathlib import Path
from datetime import datetime

SCRIPTS_DIR = Path(__file__).parent
PIDDIR = SCRIPTS_DIR / ".pids"

# Watcher definitions
WATCHERS = {
    "filesystem": {
        "name": "Filesystem Watcher",
        "script": "filesystem_watcher.py",
        "mode": "fork",
        "interval": "2s"
    },
    "gmail": {
        "name": "Gmail Watcher",
        "script": "gmail_watcher.py",
        "mode": "fork",
        "interval": "120s"
    },
    "whatsapp": {
        "name": "WhatsApp Watcher",
        "script": "whatsapp_watcher.py",
        "mode": "fork",
        "interval": "30s"
    },
    "linkedin": {
        "name": "LinkedIn Poster",
        "script": "linkedin_poster.py",
        "mode": "fork",
        "interval": "on-demand"
    },
    "email-mcp": {
        "name": "Email MCP Server",
        "script": "email-mcp/index.js",
        "mode": "fork",
        "interval": "always-on"
    }
}

def read_pid_file(name):
    """Read PID from pid file."""
    pidfile = PIDDIR / f"{name}.pid"
    if pidfile.exists():
        try:
            return int(pidfile.read_text().strip())
        except:
            return None
    return None

def find_watcher_processes():
    """Find all running watcher processes."""
    running = {}
    
    # Check PID files first
    for key, watcher in WATCHERS.items():
        pid = read_pid_file(key)
        if pid:
            try:
                proc = psutil.Process(pid)
                if proc.is_running():
                    running[key] = {
                        'pid': pid,
                        'cpu': proc.cpu_percent() or 0.0,
                        'memory_mb': (proc.memory_info().rss or 0) / 1024 / 1024,
                        'memory_percent': proc.memory_percent() or 0.0,
                        'status': 'online'
                    }
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
    
    # Also scan processes for any not in PID files
    for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'cpu_percent', 'memory_percent', 'memory_info']):
        try:
            cmdline = ' '.join(proc.info['cmdline'] or [])
            for key, watcher in WATCHERS.items():
                if key not in running and (watcher['script'] in cmdline or watcher['name'].lower() in cmdline.lower()):
                    running[key] = {
                        'pid': proc.info['pid'],
                        'cpu': proc.info['cpu_percent'] or 0.0,
                        'memory_mb': (proc.info['memory_info'].rss or 0) / 1024 / 1024,
                        'memory_percent': proc.info['memory_percent'] or 0.0,
                        'status': 'online'
                    }
                    break
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return running

def print_status_table(running):
    """Print a formatted status table."""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════════════════════════════╗")
    print("║                           🤖 AI Employee Watcher Status                                    ║")
    print("╠════════════════════════════════════════════════════════════════════════════════════════════╣")
    print(f"║  Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}                                                            ║")
    print("╠════════════════════════════════════════════════════════════════════════════════════════════╣")
    print("║  ID  │ Name                  │ Mode     │ CPU    │ Memory   │ Interval   │ Status          ║")
    print("╠══════╪═══════════════════════╪══════════╪════════╪══════════╪════════════╪═════════════════╣")
    
    for key, watcher in WATCHERS.items():
        name = watcher['name'][:21]
        mode = watcher['mode'][:8]
        interval = watcher['interval'][:10]
        
        if key in running:
            proc = running[key]
            cpu_str = f"{proc['cpu']:.1f}%"
            mem_str = f"{proc['memory_mb']:.1f} MB"
            status = "🟢 Online"
            pid_info = f" (PID: {proc['pid']})"
        else:
            cpu_str = "0.0%"
            mem_str = "0.0 MB"
            status = "🔴 Offline"
            pid_info = ""
        
        print(f"║  {key[:4]:<4}│ {name:<21}│ {mode:<8}│ {cpu_str:>6} │ {mem_str:>8} │ {interval:<10} │ {status:<15} ║")
    
    print("╠════════════════════════════════════════════════════════════════════════════════════════════╣")
    
    # Summary
    online_count = len(running)
    total_count = len(WATCHERS)
    offline_count = total_count - online_count
    
    print(f"║  Summary: {online_count}/{total_count} watchers online │ {offline_count} offline                              ║")
    
    # Quick commands
    print("╠════════════════════════════════════════════════════════════════════════════════════════════╣")
    print("║  Quick Commands:                                                                             ║")
    print("║  • Start all:   ./watcher_scripts/start_all.sh                                              ║")
    print("║  • Stop all:    pkill -f watcher_scripts                                                    ║")
    print("║  • Start LinkedIn: python watcher_scripts/linkedin_poster.py                                ║")
    print("╚════════════════════════════════════════════════════════════════════════════════════════════╝")
    print("\n")

def main():
    """Main function."""
    print("\n🔍 Scanning for running watcher processes...")
    running = find_watcher_processes()
    print_status_table(running)
    
    # Check specifically for LinkedIn
    if 'linkedin' not in running:
        print("⚠️  LinkedIn Poster is not running. It's a manual/on-demand watcher.")
        print("   Run: python watcher_scripts/linkedin_poster.py\n")

if __name__ == "__main__":
    main()
