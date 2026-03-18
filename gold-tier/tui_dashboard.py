"""
tui_dashboard.py - Professional Terminal UI for AI Employee

A beautiful, organized terminal dashboard using the rich library.
"""

from rich.console import Console
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text
from rich.live import Live
from rich.align import Align
from rich import box
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import os


class TUIDashboard:
    """
    Professional Terminal UI Dashboard for AI Employee.
    """

    def __init__(self, vault_path: str):
        """
        Initialize the TUI dashboard.

        Args:
            vault_path: Path to the Obsidian vault
        """
        self.vault_path = Path(vault_path)
        self.console = Console()
        
        # Folder paths
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.dashboard_file = self.vault_path / 'Dashboard.md'

        # Color scheme
        self.colors = {
            'primary': 'bold cyan',
            'success': 'bold green',
            'warning': 'bold yellow',
            'danger': 'bold red',
            'info': 'bold blue',
            'muted': 'dim white',
        }

    def _get_status_counts(self) -> Dict[str, int]:
        """Count items in each folder."""
        return {
            'inbox': len(list(self.inbox.glob('*'))) if self.inbox.exists() else 0,
            'needs_action': len(list(self.needs_action.glob('*.md'))) if self.needs_action.exists() else 0,
            'pending_approval': len(list(self.pending_approval.glob('*.md'))) if self.pending_approval.exists() else 0,
            'approved': len(list(self.approved.glob('*.md'))) if self.approved.exists() else 0,
            'done_today': len([
                f for f in self.done.glob('*.md')
                if f.stat().st_mtime > datetime.now().timestamp() - 86400
            ]) if self.done.exists() else 0,
        }

    def _get_recent_activity(self, limit: int = 5) -> List[Dict]:
        """Get recent completed tasks."""
        if not self.done.exists():
            return []
        
        recent_files = sorted(
            self.done.glob('*.md'),
            key=lambda f: f.stat().st_mtime,
            reverse=True
        )[:limit]
        
        activities = []
        for f in recent_files:
            timestamp = datetime.fromtimestamp(f.stat().st_mtime).strftime('%H:%M')
            activities.append({
                'time': timestamp,
                'name': f.stem,
                'path': f.name
            })
        return activities

    def _get_pending_tasks(self, limit: int = 5) -> List[Dict]:
        """Get pending tasks from Needs_Action."""
        if not self.needs_action.exists():
            return []
        
        pending_files = sorted(
            self.needs_action.glob('*.md'),
            key=lambda f: f.stat().st_mtime
        )[:limit]
        
        tasks = []
        for f in pending_files:
            tasks.append({
                'name': f.stem.replace('_', ' ').title(),
                'path': f.name,
                'age': self._get_file_age(f)
            })
        return tasks

    def _get_file_age(self, file_path: Path) -> str:
        """Get human-readable file age."""
        age_seconds = datetime.now().timestamp() - file_path.stat().st_mtime
        if age_seconds < 60:
            return "just now"
        elif age_seconds < 3600:
            return f"{int(age_seconds / 60)}m ago"
        elif age_seconds < 86400:
            return f"{int(age_seconds / 3600)}h ago"
        else:
            return f"{int(age_seconds / 86400)}d ago"

    def _create_header(self) -> Panel:
        """Create the dashboard header."""
        title = Text()
        title.append("🤖 AI Employee Dashboard", style="bold cyan")
        
        return Panel(
            title,
            box=box.ROUNDED,
            border_style="cyan",
            padding=(0, 1),
        )

    def _create_status_panel(self, counts: Dict[str, int]) -> Panel:
        """Create the status overview panel."""
        lines = []
        
        def get_indicator(value: int, warning: int = 5, danger: int = 10) -> str:
            if value == 0:
                return "[green]✓ Clear[/green]"
            elif value < warning:
                return f"[green]{value}[/green]"
            elif value < danger:
                return f"[yellow]{value}[/yellow]"
            else:
                return f"[red]{value}[/red]"
        
        lines.append(f"📥 Inbox          [bold]{str(counts['inbox']):<6}[/bold]  {get_indicator(counts['inbox'])}")
        lines.append(f"📋 Needs Action   [bold]{str(counts['needs_action']):<6}[/bold]  {get_indicator(counts['needs_action'], 3, 8)}")
        lines.append(f"⏳ Pending        [bold]{str(counts['pending_approval']):<6}[/bold]  {get_indicator(counts['pending_approval'], 1, 5)}")
        lines.append(f"Approval")
        done_indicator = f"[green]▲{counts['done_today']}[/green]" if counts['done_today'] > 0 else "[dim]—[/dim]"
        lines.append(f"✅ Done Today     [bold]{str(counts['done_today']):<6}[/bold]  {done_indicator}")
        
        return Panel(
            "\n".join(lines),
            title="[bold]Status[/bold]",
            box=box.ROUNDED,
            border_style="green",
            padding=(0, 1),
        )

    def _create_tasks_panel(self, tasks: List[Dict]) -> Panel:
        """Create the pending tasks panel."""
        if not tasks:
            return Panel(
                Align.center("[green]✓ No pending tasks[/green]"),
                title="[bold]Priority Tasks[/bold]",
                box=box.ROUNDED,
                border_style="yellow",
                padding=(1, 2),
            )
        
        lines = []
        for task in tasks:
            lines.append(f"{task['name'][:50]}  [dim]{task['age']}[/dim]")
        
        return Panel(
            "\n".join(lines),
            title="[bold]Priority Tasks[/bold]",
            box=box.ROUNDED,
            border_style="yellow",
            padding=(0, 1),
        )

    def _create_activity_panel(self, activities: List[Dict]) -> Panel:
        """Create the recent activity panel."""
        if not activities:
            return Panel(
                Align.center("[dim]No recent activity[/dim]"),
                title="[bold]Recent Activity[/bold]",
                box=box.ROUNDED,
                border_style="blue",
                padding=(1, 2),
            )
        
        lines = []
        for activity in activities:
            lines.append(f"[dim]{activity['time']}[/dim]  {activity['name'][:50]}")
        
        return Panel(
            "\n".join(lines),
            title="[bold]Recent Activity[/bold]",
            box=box.ROUNDED,
            border_style="blue",
            padding=(0, 1),
        )

    def _create_system_panel(self) -> Panel:
        """Create the system status panel."""
        watcher_active = (self.vault_path.parent / 'watchers').exists()
        watcher_status = "[green]● Ready[/green]" if watcher_active else "[yellow]● Not Running[/yellow]"
        dry_run = "[yellow]● Dry-Run[/yellow]" if os.getenv('DRY_RUN', 'true') == 'true' else "[green]● Live[/green]"
        
        lines = [
            f"File Watcher   {watcher_status}",
            f"Dashboard      [green]● Active[/green]",
            f"Security       {dry_run}",
            f"Logging        [green]● Recording[/green]",
        ]
        
        return Panel(
            "\n".join(lines),
            title="[bold]System[/bold]",
            box=box.ROUNDED,
            border_style="dim",
            padding=(0, 1),
        )

    def _create_quick_actions_panel(self) -> Panel:
        """Create the quick actions panel."""
        lines = [
            f"[bold cyan][1][/bold cyan]  Process Tasks",
            f"[bold cyan][2][/bold cyan]  Update Dashboard",
            f"[bold cyan][3][/bold cyan]  View Logs",
            f"[bold cyan][r][/bold cyan]  Refresh",
            f"[bold cyan][q][/bold cyan]  Quit",
        ]
        
        return Panel(
            "\n".join(lines),
            title="[bold]Actions[/bold]",
            box=box.ROUNDED,
            border_style="cyan",
            padding=(0, 1),
        )

    def _create_footer(self) -> Panel:
        """Create the dashboard footer."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        footer_text = f"Updated: {now} | AI Employee v0.3 | Press 'q' to quit"
        
        return Panel(
            Align.center(footer_text),
            box=box.ASCII,
            border_style="dim",
            padding=(0, 1),
        )

    def _create_layout(self, counts: Dict[str, int]) -> Layout:
        """Create the full dashboard layout."""
        layout = Layout()
        
        # Get data
        tasks = self._get_pending_tasks()
        activities = self._get_recent_activity()
        
        # Build simple vertical layout (fits any terminal width)
        layout.split(
            Layout(name="header", size=3),
            Layout(name="status", size=8),
            Layout(name="tasks"),
            Layout(name="activity"),
            Layout(name="bottom"),
            Layout(name="footer", size=3),
        )
        
        # Update panels
        layout["header"].update(self._create_header())
        layout["status"].update(self._create_status_panel(counts))
        layout["tasks"].update(self._create_tasks_panel(tasks))
        layout["activity"].update(self._create_activity_panel(activities))
        
        # Bottom row - system and actions side by side (smaller)
        layout["bottom"].split_row(
            Layout(name="system"),
            Layout(name="actions"),
        )
        layout["system"].update(self._create_system_panel())
        layout["actions"].update(self._create_quick_actions_panel())
        
        layout["footer"].update(self._create_footer())
        
        return layout

    def display(self):
        """Display the dashboard once."""
        counts = self._get_status_counts()
        layout = self._create_layout(counts)
        self.console.print(layout)

    def run_live(self):
        """Run the dashboard in live mode with auto-refresh."""
        from rich.live import Live
        
        def generate_layout():
            counts = self._get_status_counts()
            return self._create_layout(counts)
        
        with Live(
            generate_layout(),
            console=self.console,
            refresh_per_second=1,
            screen=True,
        ) as live:
            while True:
                live.update(generate_layout())
                import time
                time.sleep(1)

    def run_interactive(self):
        """Run the dashboard in interactive mode."""
        from rich.prompt import Prompt
        
        while True:
            self.console.clear()
            counts = self._get_status_counts()
            layout = self._create_layout(counts)
            self.console.print(layout)
            
            # Get user input
            choice = Prompt.ask(
                "\n[bold cyan]Action[/bold cyan]",
                choices=["1", "2", "3", "4", "r", "q"],
                default="r",
                show_choices=False,
            )
            
            if choice == "q":
                self.console.print("[yellow]Goodbye! 👋[/yellow]")
                break
            elif choice == "r":
                continue
            elif choice == "1":
                self.console.print("[cyan]Processing pending tasks...[/cyan]")
                # Add task processing logic here
            elif choice == "2":
                self.console.print("[cyan]Updating dashboard...[/cyan]")
                # Add dashboard update logic here
            elif choice == "3":
                self.console.print("[cyan]Opening logs...[/cyan]")
                # Add log viewing logic here
            elif choice == "4":
                self.console.print("[cyan]Checking inbox...[/cyan]")
                # Add inbox checking logic here


def main():
    """Entry point for the TUI dashboard."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='AI Employee TUI Dashboard'
    )
    parser.add_argument(
        'vault_path',
        nargs='?',
        default='./AI_Employee_Vault',
        help='Path to the Obsidian vault'
    )
    parser.add_argument(
        '--live',
        action='store_true',
        help='Run in live auto-refresh mode'
    )
    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Run in interactive mode'
    )
    
    args = parser.parse_args()
    
    dashboard = TUIDashboard(args.vault_path)
    
    if args.live:
        dashboard.run_live()
    elif args.interactive:
        dashboard.run_interactive()
    else:
        dashboard.display()


if __name__ == '__main__':
    main()
