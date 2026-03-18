#!/usr/bin/env python3
"""
AI Employee Vault - Perfectly Aligned Dashboard
No emojis in data columns - icons in separate column
"""

import os, sys, subprocess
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

SERVICES = [
    ("filesystem", "Filesystem Watcher"),
    ("gmail",      "Gmail Watcher"),
    ("email_mcp",  "Email MCP Server"),
    ("linkedin",   "LinkedIn Poster"),
]

FOLDERS = [
    ("Inbox",          "Inbox"),
    ("Needs_Action",   "Needs Action"),
    ("Pending_Approval", "Pending Approval"),
    ("Approved",       "Approved"),
    ("Done",           "Done"),
]

def count(folder):
    path = VAULT / folder
    if not path.exists():
        return 0
    return len([f for f in path.iterdir() if f.is_file()])

def get_status(sid):
    for proc in psutil.process_iter(['pid', 'cmdline']):
        try:
            cmdline = ' '.join(proc.info['cmdline'] or [])
            if sid.replace('_', '') in cmdline.replace('_', ''):
                try:
                    p = psutil.Process(proc.info['pid'])
                    mem = p.memory_info().rss / 1024 / 1024
                    return "ONLINE", str(proc.info['pid']), mem
                except:
                    return "ONLINE", str(proc.info['pid']), 0
        except:
            continue
    return "OFFLINE", "-", 0

def main():
    # Calculate dynamic width based on content
    WIDTH = 70
    
    print()
    print("=" * WIDTH)
    print("  AI EMPLOYEE VAULT - DASHBOARD")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * WIDTH)
    print()
    
    # Services
    print("SERVICES")
    print("-" * WIDTH)
    print(f"  {'Name':<25} {'Status':<10} {'PID':>8} {'Memory':>10}")
    print("-" * WIDTH)
    
    online_count = 0
    for sid, name in SERVICES:
        status, pid, mem = get_status(sid)
        if status == "ONLINE":
            online_count += 1
            if mem > 0:
                mem_str = f"{mem:>8.0f} MB"
            else:
                mem_str = f"{'-':>10}"
            pid_str = f"{pid:>8}"
        else:
            mem_str = f"{'-':>10}"
            pid_str = f"{'-':>8}"
        
        print(f"  {name:<25} {status:<10} {pid_str:>8} {mem_str:>10}")
    
    print("-" * WIDTH)
    print(f"  Total: {online_count}/{len(SERVICES)} online")
    print()
    
    # Vault Status
    print("VAULT STATUS")
    print("-" * WIDTH)
    
    total = 0
    for folder_key, folder_name in FOLDERS:
        cnt = count(folder_key)
        total += cnt
        print(f"  {folder_name:<25} {cnt:>10}")
    
    print("-" * WIDTH)
    print(f"  {'TOTAL':<25} {total:>10}")
    print()
    
    # Controls
    print("CONTROLS")
    print("-" * WIDTH)
    print("  [S] Start all watchers")
    print("  [L] Post LinkedIn")
    print("  [Q] Quit")
    print("=" * WIDTH)
    print()

if __name__ == "__main__":
    main()
