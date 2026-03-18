"""
orchestrator.py - Master Orchestrator for AI Employee

This script:
1. Coordinates the workflow tiers: Inbox → Watcher → Processor → Done
2. Monitors the Needs_Action folder for pending tasks
3. Triggers AI agents (Qwen Code or Claude Code) to process tasks
4. Updates workflow state and Dashboard.md
5. Implements autonomous task completion loop

Workflow Tiers:
- Inbox: Incoming items (file drops, emails, etc.)
- Watcher: Detects new items and creates action files
- Processor: AI agent processes tasks
- Done: Completed tasks

Usage:
    python orchestrator.py /path/to/vault [--dry-run]
    python orchestrator.py /path/to/vault --tui    # Interactive TUI
"""

import os
import sys
import subprocess
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Dict, Any
import re

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Try to import rich for TUI, fallback gracefully
try:
    from rich.console import Console
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False


class Orchestrator:
    """
    Main orchestrator for the AI Employee system.

    Coordinates between watchers, Qwen Code (or Claude Code), and the vault.
    """
    
    def __init__(self, vault_path: str, dry_run: bool = False):
        """
        Initialize the orchestrator.

        Args:
            vault_path: Path to the Obsidian vault
            dry_run: If True, log actions without executing
        """
        self.vault_path = Path(vault_path)
        self.dry_run = dry_run
        self.logger = logging.getLogger(__name__)

        # Folder paths
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.dashboard = self.vault_path / 'Dashboard.md'
        self.logs = self.vault_path / 'Logs'
        
        # Workflow state file
        self.workflow_state_file = self.vault_path.parent / 'workflow_state.json'
        self.workflow_state = self._load_workflow_state()

        # Ensure directories exist
        for folder in [self.inbox, self.needs_action, self.done,
                       self.pending_approval, self.approved]:
            folder.mkdir(parents=True, exist_ok=True)

        self.logger.info(f'Orchestrator initialized for vault: {self.vault_path}')
        self.logger.info(f'Dry run mode: {dry_run}')
    
    def _load_workflow_state(self) -> Dict:
        """Load workflow state from JSON file."""
        if self.workflow_state_file.exists():
            try:
                with open(self.workflow_state_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                self.logger.warning(f'Could not load workflow state: {e}')
        
        return {
            "workflow_version": "1.0",
            "last_updated": None,
            "tiers": {
                "inbox": {"status_counts": {"pending": 0, "processing": 0, "done": 0}},
                "watcher": {"status_counts": {"pending": 0, "processing": 0, "done": 0}},
                "processor": {"status_counts": {"pending": 0, "processing": 0, "done": 0}}
            },
            "tasks": {},
            "statistics": {
                "total_received": 0,
                "total_processed": 0,
                "total_pending": 0,
                "processing_errors": 0
            }
        }
    
    def _save_workflow_state(self):
        """Save workflow state to JSON file."""
        self.workflow_state['last_updated'] = datetime.now().isoformat()
        
        if not self.dry_run:
            try:
                with open(self.workflow_state_file, 'w') as f:
                    json.dump(self.workflow_state, f, indent=2)
                self.logger.debug('Workflow state saved')
            except Exception as e:
                self.logger.error(f'Could not save workflow state: {e}')
    
    def _update_task_state(self, task_id: str, status: str, metadata: Dict = None):
        """Update task state in workflow tracking."""
        if task_id not in self.workflow_state['tasks']:
            self.workflow_state['tasks'][task_id] = {
                'created': datetime.now().isoformat(),
                'status': 'pending',
                'history': []
            }
        
        task = self.workflow_state['tasks'][task_id]
        old_status = task['status']
        task['status'] = status
        task['updated'] = datetime.now().isoformat()
        
        if metadata:
            task.update(metadata)
        
        task['history'].append({
            'timestamp': datetime.now().isoformat(),
            'from': old_status,
            'to': status
        })
        
        self.logger.info(f"Task {task_id}: {old_status} → {status}")
        self._save_workflow_state()
    
    def count_pending_items(self) -> Dict[str, int]:
        """Count items in various folders."""
        return {
            'inbox': len(list(self.inbox.glob('*'))),
            'needs_action': len(list(self.needs_action.glob('*.md'))),
            'pending_approval': len(list(self.pending_approval.glob('*.md'))),
            'done_today': len([
                f for f in self.done.glob('*.md')
                if f.stat().st_mtime > datetime.now().timestamp() - 86400
            ])
        }
    
    def update_dashboard(self) -> Path:
        """Update the Dashboard.md with current status."""
        counts = self.count_pending_items()
        
        # Get recent activity
        recent_files = list(self.done.glob('*.md'))[:5]
        recent_activity = []
        for f in recent_files:
            timestamp = datetime.fromtimestamp(f.stat().st_mtime).strftime('%Y-%m-%d %H:%M')
            recent_activity.append(f"- [{timestamp}] {f.name}")
        
        # Get pending approvals
        approvals = list(self.pending_approval.glob('*.md'))
        approval_list = []
        for a in approvals:
            approval_list.append(f"- [ ] **{a.name}** (requires review)")
        
        if not approval_list:
            approval_list = ["*No pending approvals*"]
        
        content = f'''---
last_updated: {datetime.now().isoformat()}
status: active
---

# AI Employee Dashboard

## Quick Status
| Metric | Value |
|--------|-------|
| Pending Tasks | {counts['needs_action']} |
| Inbox Items | {counts['inbox']} |
| Pending Approvals | {counts['pending_approval']} |
| Completed Today | {counts['done_today']} |

## Today's Priorities
- [ ] Review Inbox
- [ ] Process Needs_Action items
- [ ] Check Pending Approvals
- [ ] Update Dashboard

## Active Projects
*Update as projects are added*

## Recent Activity
{chr(10).join(recent_activity) if recent_activity else '*No recent activity*'}

## Pending Approvals
{chr(10).join(approval_list)}

## Alerts
*No alerts*

---
*Generated by AI Employee Orchestrator v0.1*
'''
        
        if not self.dry_run:
            self.dashboard.write_text(content)
            self.logger.info('Dashboard updated')
        else:
            self.logger.info(f'[DRY RUN] Would update dashboard')
        
        return self.dashboard
    
    def get_pending_tasks(self) -> List[Path]:
        """Get list of pending task files."""
        return sorted(
            self.needs_action.glob('*.md'),
            key=lambda f: f.stat().st_mtime
        )
    
    def process_task(self, task_file: Path) -> bool:
        """
        Process a single task file using AI agent.

        Args:
            task_file: Path to the task file

        Returns:
            True if task was processed successfully
        """
        task_id = task_file.stem
        self.logger.info(f'Processing task: {task_id}')
        
        # Update state: pending → processing
        self._update_task_state(task_id, 'processing')
        self._log_activity(task_id, 'STARTED_PROCESSING', f'Task file: {task_file.name}')

        if self.dry_run:
            self.logger.info(f'[DRY RUN] Would process: {task_id}')
            self._update_task_state(task_id, 'done', {'result': 'dry_run'})
            self._log_activity(task_id, 'COMPLETED', 'Dry run - no action taken')
            return True

        try:
            # Read task content
            task_content = task_file.read_text()
            
            # Build the AI agent prompt
            prompt = f'''I need you to process this task file.

Task file content:
{task_content}

Please:
1. Read and understand the task requirements
2. Execute the necessary actions
3. Update the task file with your progress and results
4. Add a completion timestamp when done
5. If you need approval for any action, create an approval request file in /Pending_Approval

Format your response as markdown and update the task file appropriately.'''
            
            # Try AI agents in order: Qwen Code first, then Claude Code
            ai_commands = [
                ['qwen', '-y', '-p', prompt],  # Qwen Code with YOLO mode
                ['qwen', '-y', prompt],  # Qwen Code (alternative syntax)
                ['claude', '--prompt', prompt],  # Claude Code
            ]
            
            success = False
            for cmd in ai_commands:
                try:
                    result = subprocess.run(
                        cmd,
                        capture_output=True,
                        text=True,
                        timeout=300  # 5 minute timeout
                    )
                    
                    if result.returncode == 0:
                        self.logger.info(f'Task processed successfully: {task_id}')
                        success = True
                        break
                    else:
                        self.logger.debug(f'AI agent error: {result.stderr}')
                        continue  # Try next command
                
                except subprocess.TimeoutExpired:
                    self.logger.error(f'Timeout processing task: {task_id}')
                    self._update_task_state(task_id, 'pending', {'error': 'timeout'})
                    self._log_activity(task_id, 'ERROR', 'Processing timeout')
                    return False
                except FileNotFoundError:
                    continue  # Try next command
                except Exception as e:
                    self.logger.error(f'Error processing task: {e}')
                    continue
            
            if not success:
                raise Exception('No AI agent available (tried qwen-code and claude-code)')
            
            # Move to Done folder
            done_path = self.done / task_file.name
            task_file.rename(done_path)
            
            # Update task file with completion info
            done_content = done_path.read_text()
            if '---' in done_content:
                # Add status to frontmatter
                done_content = done_content.replace(
                    '---\n',
                    f'---\nstatus: completed\ncompleted_at: {datetime.now().isoformat()}\n',
                    1
                )
            else:
                # Add frontmatter
                done_content = f'''---
status: completed
completed_at: {datetime.now().isoformat()}
---

{done_content}'''
            
            done_path.write_text(done_content)
            
            # Update state: processing → done
            self._update_task_state(task_id, 'done', {
                'completed_at': datetime.now().isoformat(),
                'result': 'success',
                'tier': 'processor'
            })
            self._log_activity(task_id, 'COMPLETED', f'Moved to Done folder')
            
            # Update statistics
            self.workflow_state['statistics']['total_processed'] += 1
            
            return True
            
        except Exception as e:
            self.logger.error(f'Failed to process task {task_id}: {e}')
            self._update_task_state(task_id, 'pending', {'error': str(e)})
            self._log_activity(task_id, 'FAILED', str(e))
            self.workflow_state['statistics']['processing_errors'] += 1
            return False
    
    def _log_activity(self, task_id: str, action: str, details: str = ""):
        """Log activity to the Logs folder."""
        log_file = self.logs / f"{datetime.now().strftime('%Y-%m-%d')}.md"
        
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"- [{timestamp}] **{task_id}**: {action}\n"
        if details:
            log_entry += f"  - {details}\n"
        
        if not self.dry_run:
            try:
                if log_file.exists():
                    with open(log_file, 'a') as f:
                        f.write(log_entry)
                else:
                    log_file.write_text(f"# Activity Log - {datetime.now().strftime('%Y-%m-%d')}\n\n{log_entry}")
            except Exception as e:
                self.logger.error(f'Could not write log: {e}')
    
    def check_approvals(self) -> List[Path]:
        """Check for approved files ready for execution."""
        return list(self.approved.glob('*.md'))
    
    def run_cycle(self) -> int:
        """
        Run one processing cycle.
        
        Returns:
            Number of tasks processed
        """
        tasks_processed = 0
        
        # Update dashboard first
        self.update_dashboard()
        
        # Get pending tasks
        pending_tasks = self.get_pending_tasks()
        
        if not pending_tasks:
            self.logger.info('No pending tasks')
            return 0
        
        self.logger.info(f'Found {len(pending_tasks)} pending task(s)')
        
        # Process each task
        for task_file in pending_tasks:
            if self.process_task(task_file):
                tasks_processed += 1
        
        # Update dashboard after processing
        self.update_dashboard()
        
        return tasks_processed
    
    def run_continuous(self, check_interval: int = 60):
        """
        Run the orchestrator continuously.
        
        Args:
            check_interval: Seconds between cycles (default: 60)
        """
        import time
        
        self.logger.info(f'Starting continuous mode (interval: {check_interval}s)')
        
        try:
            while True:
                self.run_cycle()
                time.sleep(check_interval)
        except KeyboardInterrupt:
            self.logger.info('Orchestrator stopped by user')


def main():
    """Entry point for the orchestrator."""
    import argparse

    parser = argparse.ArgumentParser(
        description='AI Employee Orchestrator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s /path/to/vault                    # Run single cycle
  %(prog)s /path/to/vault --continuous       # Run continuously
  %(prog)s /path/to/vault --tui              # Interactive TUI dashboard
  %(prog)s /path/to/vault --dashboard        # Show TUI dashboard once
        '''
    )
    parser.add_argument(
        'vault_path',
        help='Path to the Obsidian vault'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Log actions without executing'
    )
    parser.add_argument(
        '--continuous',
        action='store_true',
        help='Run continuously (default: single cycle)'
    )
    parser.add_argument(
        '--interval',
        type=int,
        default=60,
        help='Seconds between cycles (default: 60)'
    )
    parser.add_argument(
        '--tui',
        action='store_true',
        help='Launch interactive TUI dashboard'
    )
    parser.add_argument(
        '--dashboard',
        action='store_true',
        help='Show TUI dashboard snapshot (single view)'
    )

    args = parser.parse_args()

    # Handle TUI modes
    if args.tui or args.dashboard:
        if not RICH_AVAILABLE:
            print("Error: 'rich' library not installed.")
            print("Install with: pip install rich")
            sys.exit(1)
        
        from tui_dashboard import TUIDashboard
        dashboard = TUIDashboard(args.vault_path)
        
        if args.tui:
            dashboard.run_interactive()
        else:
            dashboard.display()
        return

    orchestrator = Orchestrator(args.vault_path, args.dry_run)

    if args.continuous:
        orchestrator.run_continuous(args.interval)
    else:
        tasks = orchestrator.run_cycle()
        print(f'Processed {tasks} task(s)')


if __name__ == '__main__':
    main()
