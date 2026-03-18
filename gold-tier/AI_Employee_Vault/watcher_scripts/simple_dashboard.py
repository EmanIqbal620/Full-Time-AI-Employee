#!/usr/bin/env python3
"""
AI Employee Vault - Simple Dashboard
Works on all terminals
"""

import os, sys, time, subprocess, threading
from pathlib import Path
from datetime import datetime

try:
    import psutil
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "psutil", "-q"])
    import psutil

VAULT = Path("/mnt/d/hackathons/hackathon-0/silver-tier/AI_Employee_Vault")
VENV = str(VAULT / "watcher_scripts/.venv/bin/python")
WATCHER_DIR = VAULT / "watcher_scripts"

SERVICES = ["filesystem", "gmail", "email_mcp", "linkedin"]
processes = {}
start_time = datetime.now()

def count(folder):
    path = VAULT / folder
    if not path.exists(): return 0
    return len([f for f in path.iterdir() if f.is_file()])

def get_status(sid):
    info = processes.get(sid, {})
    if info.get("status") == "online":
        return "ONLINE", info.get("pid", "?"), info.get("mem", 0)
    return "OFFLINE", "-", 0

def start_watcher(name):
    script = WATCHER_DIR / f"{name}_watcher.py" if name != "email_mcp" else Path.home() / "email-mcp/index.js"
    if name == "email_mcp":
        cmd = ["node", str(script)]
        cwd = str(script.parent)
    else:
        cmd = [VENV, str(script)]
        cwd = str(WATCHER_DIR)
    
    try:
        proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        processes[name] = {"status": "online", "pid": proc.pid, "mem": 0}
        print(f"Started {name} (PID: {proc.pid})")
    except Exception as e:
        print(f"Failed to start {name}: {e}")

def render():
    os.system("clear")
    
    online = sum(1 for s in SERVICES if processes.get(s, {}).get("status") == "online")
    
    print("=" * 50)
    print("  AI EMPLOYEE VAULT - DASHBOARD")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print()
    print("SERVICES:")
    print("-" * 50)
    print(f"  {'Name':<20} {'Status':<10} {'PID':<8} {'Memory'}")
    print("-" * 50)
    
    for sid in SERVICES:
        status, pid, mem = get_status(sid)
        mem_str = f"{mem:.0f}MB" if mem > 0 else "-"
        print(f"  {sid:<20} {status:<10} {pid:<8} {mem_str}")
    
    print()
    print("VAULT STATUS:")
    print("-" * 50)
    print(f"  Inbox:           {count('Inbox')}")
    print(f"  Needs Action:    {count('Needs_Action')}")
    print(f"  Pending Approval:{count('Pending_Approval')}")
    print(f"  Approved:        {count('Approved')}")
    print(f"  Done:            {count('Done')}")
    print()
    print("=" * 50)
    print("Commands: [S]tart  [Q]uit")
    print("=" * 50)

def main():
    print("Dashboard started. Press S to start watchers, Q to quit.")
    time.sleep(2)
    render()
    
    while True:
        try:
            ch = input("\nCommand: ").strip().lower()
            if ch == 's':
                for svc in SERVICES:
                    if svc != "linkedin":  # LinkedIn is on-demand
                        start_watcher(svc)
                time.sleep(1)
                render()
            elif ch == 'q':
                print("Goodbye!")
                break
            else:
                print("Unknown command. Use S or Q.")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
