#!/usr/bin/env python3
"""
AI Employee Vault - Aligned Dashboard
Text left-aligned, numbers right-aligned, icons consistent
"""

import os, sys, time, subprocess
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
    ("filesystem", "📂 Filesystem Watcher"),
    ("gmail",      "📧 Gmail Watcher"),
    ("email_mcp",  "⚡ Email MCP Server"),
    ("linkedin",   "💼 LinkedIn Poster"),
]

processes = {}
start_time = datetime.now()

def count(folder):
    path = VAULT / folder
    if not path.exists():
        return 0
    return len([f for f in path.iterdir() if f.is_file()])

def get_status(sid):
    info = processes.get(sid, {})
    if info.get("status") == "online":
        return "ONLINE", info.get("pid", "?"), info.get("mem", 0)
    return "OFFLINE", "-", 0

def start_watcher(name):
    if name == "email_mcp":
        script = Path.home() / "email-mcp/index.js"
        cmd = ["node", str(script)]
        cwd = str(script.parent)
    else:
        script = WATCHER_DIR / f"{name}_watcher.py"
        cmd = [VENV, str(script)]
        cwd = str(WATCHER_DIR)
    
    try:
        proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        processes[name] = {"status": "online", "pid": proc.pid, "mem": 0}
        print(f"  Started: {name} (PID: {proc.pid})")
    except Exception as e:
        print(f"  Failed: {name} - {e}")

def session_time():
    s = int((datetime.now() - start_time).total_seconds())
    h, r = divmod(s, 3600)
    m, sec = divmod(r, 60)
    return f"{h:02d}:{m:02d}:{sec:02d}"

def render():
    print()
    print("┌" + "─" * 60 + "┐")
    print("│  🤖  AI EMPLOYEE VAULT - DASHBOARD" + " " * 21 + "│")
    print("│     " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "  •  Session: " + session_time() + " " * 10 + "│")
    print("├" + "─" * 60 + "┤")
    print()
    
    # Services
    print("│  SERVICES" + " " * 50 + "│")
    print("│  " + "─" * 58 + "│")
    print("│  Name                      Status       PID      Memory    │")
    print("│  " + "─" * 58 + "│")
    
    online_count = 0
    for sid, name in SERVICES:
        status, pid, mem = get_status(sid)
        if status == "ONLINE":
            online_count += 1
            mem_str = f"{mem:>6.0f} MB" if mem > 0 else "     -"
            pid_str = f"{pid:>8}"
        else:
            mem_str = "     -"
            pid_str = "       -"
        
        print(f"│  {name:<27} {status:<12} {pid_str:>8}  {mem_str:>8} │")
    
    print("│  " + "─" * 58 + "│")
    print(f"│  Total: {online_count}/{len(SERVICES)} online" + " " * 34 + "│")
    print()
    
    # Vault Status
    print("│  VAULT STATUS" + " " * 46 + "│")
    print("│  " + "─" * 58 + "│")
    
    folders = [
        ("📥 Inbox",          "Inbox"),
        ("⚡ Needs Action",   "Needs_Action"),
        ("⏳ Pending Approval", "Pending_Approval"),
        ("✅ Approved",       "Approved"),
        ("🏁 Done",           "Done"),
    ]
    
    total = 0
    for icon, folder in folders:
        cnt = count(folder)
        total += cnt
        print(f"│  {icon:<20} {cnt:>8} │")
    
    print("│  " + "─" * 58 + "│")
    print(f"│  Total Items: {total:>8} " + " " * 36 + "│")
    print()
    
    # Controls
    print("│  CONTROLS" + " " * 50 + "│")
    print("│  " + "─" * 58 + "│")
    print("│  [S] Start all watchers                                      │")
    print("│  [L] Post LinkedIn                                           │")
    print("│  [R] Refresh                                                 │")
    print("│  [Q] Quit                                                    │")
    print("└" + "─" * 60 + "┘")
    print()

def main():
    import termios, tty, select
    
    render()
    
    def get_key():
        try:
            if not sys.stdin.isatty():
                return None
            if select.select([sys.stdin], [], [], 0.5)[0]:
                fd = sys.stdin.fileno()
                old = termios.tcgetattr(fd)
                try:
                    tty.setraw(fd)
                    return sys.stdin.read(1).lower()
                finally:
                    termios.tcsetattr(fd, termios.TCSADRAIN, old)
        except:
            pass
        return None
    
    while True:
        key = get_key()
        
        if key == 'q':
            print("\n  Goodbye!\n")
            break
        elif key == 's':
            for sid, _ in SERVICES:
                if sid != "linkedin" and processes.get(sid, {}).get("status") != "online":
                    start_watcher(sid)
            time.sleep(2)
            render()
        elif key == 'l':
            approved = list((VAULT / "Approved").glob("LINKEDIN_POST_*.md"))
            if approved:
                print(f"\n  Found {len(approved)} approved post(s)")
                start_watcher("linkedin")
            else:
                print("\n  No approved posts found")
            time.sleep(1)
            render()
        elif key == 'r':
            render()

if __name__ == "__main__":
    main()
