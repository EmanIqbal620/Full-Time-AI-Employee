#!/usr/bin/env python3
"""
Watchdog - Process Monitor

Monitors filesystem_watcher.py and gmail_watcher.py processes.
Restarts them if they crash and logs restarts to Logs/watchdog.log.
"""

import os
import sys
import time
import signal
import subprocess
from datetime import datetime
from pathlib import Path

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
WATCHER_SCRIPTS_PATH = VAULT_PATH / "watcher_scripts"
LOGS_PATH = VAULT_PATH / "Logs"
PIDS_PATH = WATCHER_SCRIPTS_PATH / ".pids"

# Processes to monitor
PROCESSES = {
    "filesystem_watcher": {
        "script": "filesystem_watcher.py",
        "description": "File System Watcher",
        "restart_delay": 5
    },
    "gmail_watcher": {
        "script": "gmail_watcher.py",
        "description": "Gmail Watcher",
        "restart_delay": 5
    }
}

CHECK_INTERVAL = 30  # Check every 30 seconds
MAX_RESTARTS = 5  # Max restarts per process before giving up
RESTART_WINDOW = 3600  # Time window for max restarts (1 hour)


def log_watchdog(message: str, level: str = "INFO"):
    """Log message to watchdog.log"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] [{level}] {message}\n"
    
    # Ensure logs directory exists
    LOGS_PATH.mkdir(parents=True, exist_ok=True)
    
    # Append to log file
    log_file = LOGS_PATH / "watchdog.log"
    with open(log_file, "a") as f:
        f.write(log_entry)
    
    # Also print to console
    print(log_entry.strip())


def get_pid_file(process_name: str) -> Path:
    """Get path to PID file for a process"""
    PIDS_PATH.mkdir(parents=True, exist_ok=True)
    return PIDS_PATH / f"{process_name}.pid"


def read_pid(process_name: str) -> int:
    """Read PID from file"""
    pid_file = get_pid_file(process_name)
    if not pid_file.exists():
        return None
    
    try:
        return int(pid_file.read_text().strip())
    except (ValueError, IOError):
        return None


def write_pid(process_name: str, pid: int):
    """Write PID to file"""
    pid_file = get_pid_file(process_name)
    pid_file.write_text(str(pid))


def clear_pid(process_name: str):
    """Clear PID file"""
    pid_file = get_pid_file(process_name)
    if pid_file.exists():
        pid_file.unlink()


def is_process_running(pid: int) -> bool:
    """Check if a process is running"""
    if pid is None:
        return False
    
    try:
        os.kill(pid, 0)  # Signal 0 checks if process exists without affecting it
        return True
    except (OSError, ProcessLookupError):
        return False


def get_process_restart_count(process_name: str) -> tuple:
    """Get restart count and first restart time in current window"""
    restart_file = LOGS_PATH / f"{process_name}_restarts.log"
    
    if not restart_file.exists():
        return 0, 0
    
    try:
        lines = restart_file.read_text().strip().split('\n')
        restarts = []
        current_time = time.time()
        
        for line in lines:
            if line.strip():
                try:
                    timestamp = float(line.strip())
                    # Only count restarts within the window
                    if current_time - timestamp < RESTART_WINDOW:
                        restarts.append(timestamp)
                except ValueError:
                    pass
        
        return len(restarts), restarts[0] if restarts else 0
    except IOError:
        return 0, 0


def record_restart(process_name: str):
    """Record a restart event"""
    restart_file = LOGS_PATH / f"{process_name}_restarts.log"
    timestamp = time.time()
    
    with open(restart_file, "a") as f:
        f.write(f"{timestamp}\n")


def clear_restart_history(process_name: str):
    """Clear restart history (called after successful window)"""
    restart_file = LOGS_PATH / f"{process_name}_restarts.log"
    if restart_file.exists():
        restart_file.unlink()


def start_process(process_name: str, process_config: dict) -> bool:
    """Start a watcher process"""
    script_path = WATCHER_SCRIPTS_PATH / process_config["script"]
    
    if not script_path.exists():
        log_watchdog(f"Script not found: {script_path}", "ERROR")
        return False
    
    try:
        # Start the process in background
        process = subprocess.Popen(
            [sys.executable, str(script_path)],
            cwd=str(WATCHER_SCRIPTS_PATH),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True  # Create new process group
        )
        
        # Write PID
        write_pid(process_name, process.pid)
        
        log_watchdog(f"Started {process_config['description']} (PID: {process.pid})")
        return True
        
    except Exception as e:
        log_watchdog(f"Failed to start {process_config['description']}: {e}", "ERROR")
        return False


def stop_process(process_name: str) -> bool:
    """Stop a watcher process"""
    pid = read_pid(process_name)
    
    if pid is None:
        return True  # Already stopped
    
    try:
        os.killpg(os.getpgid(pid), signal.SIGTERM)
        log_watchdog(f"Stopped process (PID: {pid})")
        clear_pid(process_name)
        return True
    except Exception as e:
        log_watchdog(f"Failed to stop process: {e}", "ERROR")
        return False


def check_and_restart(process_name: str, process_config: dict) -> bool:
    """Check if process is running, restart if needed"""
    pid = read_pid(process_name)
    
    # Check if process should be running
    if pid is None:
        # No PID recorded, process might not have been started
        log_watchdog(f"No PID found for {process_config['description']}, starting...")
        return start_process(process_name, process_config)
    
    # Check if process is actually running
    if is_process_running(pid):
        return True  # Process is running
    
    # Process died, check restart limits
    restart_count, first_restart = get_process_restart_count(process_name)
    
    if restart_count >= MAX_RESTARTS:
        log_watchdog(
            f"Max restarts ({MAX_RESTARTS}) reached for {process_config['description']}. "
            f"Not restarting.",
            "ERROR"
        )
        return False
    
    # Attempt restart
    log_watchdog(
        f"{process_config['description']} crashed (PID: {pid}). "
        f"Restarting... (Restart #{restart_count + 1})",
        "WARNING"
    )
    
    # Clear old PID
    clear_pid(process_name)
    
    # Wait before restart
    time.sleep(process_config["restart_delay"])
    
    # Start new process
    if start_process(process_name, process_config):
        record_restart(process_name)
        return True
    
    return False


def get_status() -> dict:
    """Get status of all monitored processes"""
    status = {}
    
    for process_name, config in PROCESSES.items():
        pid = read_pid(process_name)
        running = is_process_running(pid) if pid else False
        restart_count, _ = get_process_restart_count(process_name)
        
        status[process_name] = {
            "pid": pid,
            "running": running,
            "restart_count": restart_count,
            "description": config["description"]
        }
    
    return status


def print_status():
    """Print current status"""
    status = get_status()
    
    print("\n" + "=" * 60)
    print("🐕 WATCHDOG STATUS")
    print("=" * 60)
    
    for name, info in status.items():
        status_icon = "✅" if info["running"] else "❌"
        pid_str = f"PID: {info['pid']}" if info["pid"] else "No PID"
        restart_str = f"Restarts: {info['restart_count']}/{MAX_RESTARTS}"
        
        print(f"{status_icon} {info['description']}: {pid_str} | {restart_str}")
    
    print("=" * 60)


def run_watchdog():
    """Main watchdog loop"""
    print("=" * 60)
    print("🐕 WATCHDOG - Process Monitor")
    print("=" * 60)
    print(f"Vault: {VAULT_PATH}")
    print(f"Check Interval: {CHECK_INTERVAL}s")
    print(f"Max Restarts: {MAX_RESTARTS} per {RESTART_WINDOW}s")
    print("=" * 60)
    
    log_watchdog("Watchdog started")
    
    # Initial start of all processes
    for process_name, config in PROCESSES.items():
        start_process(process_name, config)
    
    try:
        while True:
            # Check and restart each process
            for process_name, config in PROCESSES.items():
                check_and_restart(process_name, config)
            
            # Print status periodically
            print_status()
            
            # Wait before next check
            time.sleep(CHECK_INTERVAL)
            
    except KeyboardInterrupt:
        log_watchdog("Watchdog stopped by user")
        print("\n🛑 Watchdog stopped")
        
        # Optionally stop all processes
        # for process_name in PROCESSES:
        #     stop_process(process_name)


def main():
    """Entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Watchdog Process Monitor")
    parser.add_argument("--status", action="store_true", help="Show current status")
    parser.add_argument("--start", action="store_true", help="Start all processes")
    parser.add_argument("--stop", action="store_true", help="Stop all processes")
    parser.add_argument("--restart", metavar="PROCESS", help="Restart a specific process")
    
    args = parser.parse_args()
    
    if args.status:
        print_status()
    elif args.start:
        for process_name, config in PROCESSES.items():
            start_process(process_name, config)
    elif args.stop:
        for process_name in PROCESSES:
            stop_process(process_name)
    elif args.restart:
        if args.restart in PROCESSES:
            stop_process(args.restart)
            time.sleep(2)
            start_process(args.restart, PROCESSES[args.restart])
        else:
            print(f"Unknown process: {args.restart}")
            sys.exit(1)
    else:
        run_watchdog()


if __name__ == "__main__":
    main()
