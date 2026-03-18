"""
filesystem_watcher.py - Watcher Tier for AI Employee

This watcher monitors a designated folder and creates action files
when new files are dropped. Useful for:
- Processing uploaded documents
- Handling file-based triggers
- Batch processing workflows

Workflow: Inbox → Watcher → Processor → Done

Usage:
    python filesystem_watcher.py /path/to/vault /path/to/watch
"""

import sys
import time
import shutil
import hashlib
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent

from base_watcher import BaseWatcher


class DropFolderHandler(FileSystemEventHandler):
    """Handles file system events for the drop folder."""
    
    def __init__(self, watcher: 'FileSystemWatcher'):
        self.watcher = watcher
        self.logger = self.watcher.logger
    
    def on_created(self, event):
        """Called when a file or directory is created."""
        if event.is_directory:
            return
            
        source = Path(event.src_path)
        self.logger.info(f'New file detected: {source.name}')
        
        # Skip hidden files and temporary files
        if source.name.startswith('.') or source.suffix == '.tmp':
            return
        
        try:
            self.watcher.process_file(source)
        except Exception as e:
            self.logger.error(f'Error processing file {source.name}: {e}')


class FileSystemWatcher(BaseWatcher):
    """
    Watches a folder for new files and creates action files.
    
    Implements the Watcher tier of the workflow:
    Inbox → Watcher (this) → Processor → Done
    """

    def __init__(self, vault_path: str, watch_path: str, check_interval: int = 5):
        """
        Initialize the filesystem watcher.

        Args:
            vault_path: Path to the Obsidian vault
            watch_path: Path to the folder to watch
            check_interval: Seconds between checks (default: 5 for responsive file drops)
        """
        super().__init__(vault_path, check_interval)
        self.watch_path = Path(watch_path)
        self.watch_path.mkdir(parents=True, exist_ok=True)
        self.processed_files = set()
        
        # Workflow state tracking
        self.workflow_state_file = Path(vault_path).parent / 'workflow_state.json'
        self.workflow_state = self._load_workflow_state()
    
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
        
        try:
            with open(self.workflow_state_file, 'w') as f:
                json.dump(self.workflow_state, f, indent=2)
            self.logger.debug('Workflow state saved')
        except Exception as e:
            self.logger.error(f'Could not save workflow state: {e}')
    
    def _register_inbox_item(self, item_id: str, item_name: str):
        """Register a new inbox item in workflow state."""
        self.workflow_state['tasks'][item_id] = {
            'name': item_name,
            'tier': 'inbox',
            'status': 'pending',
            'created': datetime.now().isoformat(),
            'history': []
        }
        self.workflow_state['statistics']['total_received'] += 1
        self.workflow_state['statistics']['total_pending'] += 1
        self._save_workflow_state()
        self.logger.info(f'Registered inbox item: {item_id}')
    
    def _update_item_status(self, item_id: str, old_tier: str, new_tier: str, status: str = 'pending'):
        """Update item status and tier in workflow state."""
        if item_id in self.workflow_state['tasks']:
            task = self.workflow_state['tasks'][item_id]
            task['tier'] = new_tier
            task['status'] = status
            task['updated'] = datetime.now().isoformat()
            task['history'].append({
                'timestamp': datetime.now().isoformat(),
                'from': old_tier,
                'to': new_tier
            })
        
        self._save_workflow_state()
        self.logger.info(f'Item {item_id}: {old_tier} → {new_tier} ({status})')
        
    def get_file_hash(self, filepath: Path) -> str:
        """Calculate MD5 hash of file for deduplication."""
        hash_md5 = hashlib.md5()
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    
    def check_for_updates(self) -> List[Path]:
        """
        Check for new files in the watch folder.
        Uses file hash to track processed files.
        """
        new_files = []
        for filepath in self.watch_path.iterdir():
            if filepath.is_file() and not filepath.name.startswith('.'):
                file_hash = self.get_file_hash(filepath)
                if file_hash not in self.processed_files:
                    self.logger.info(f'New file detected: {filepath.name}')
                    new_files.append(filepath)
        return new_files
    
    def process_file(self, source: Path) -> Path:
        """
        Process a new file: copy to Inbox first, then create action file.
        
        Workflow: file_drop → Inbox → Needs_Action → Processor → Done

        Args:
            source: Path to the new file

        Returns:
            Path to the created action file
        """
        # Calculate unique ID
        file_hash = self.get_file_hash(source)
        self.processed_files.add(file_hash)
        
        # Register in workflow state (Inbox tier)
        item_id = f"FILE_{file_hash[:8]}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self._register_inbox_item(item_id, source.name)

        # Step 1: Copy file to Inbox (Tier 1)
        inbox_dest = self.inbox / source.name
        shutil.copy2(source, inbox_dest)
        self.logger.info(f'Copied to Inbox: {inbox_dest}')
        
        # Step 2: Create action file in Needs_Action (Tier 2)
        action_file = self.create_action_file({
            'original_name': source.name,
            'size': source.stat().st_size,
            'inbox_path': str(inbox_dest),
            'hash': file_hash,
            'item_id': item_id
        })
        
        # Update workflow state (Inbox → Watcher/Needs_Action)
        self._update_item_status(item_id, 'inbox', 'watcher', 'pending')

        return action_file
    
    def create_action_file(self, item: Dict[str, Any]) -> Path:
        """Create a .md action file for the dropped file."""
        content = f'''---
type: file_drop
item_id: {item.get('item_id', 'unknown')}
original_name: {item['original_name']}
size: {item['size']}
file_hash: {item['hash']}
received: {datetime.now().isoformat()}
priority: normal
status: pending
tier: watcher
---

# File Drop for Processing

## File Details
- **Original Name**: {item['original_name']}
- **Size**: {item['size']} bytes
- **Location**: `{item['path']}`
- **Item ID**: {item.get('item_id', 'unknown')}

## Workflow Status
- [x] Received in Inbox
- [x] Watcher detected file
- [ ] Processor reviewing
- [ ] Task completed

## Suggested Actions
- [ ] Review file content
- [ ] Categorize and tag
- [ ] Extract relevant information
- [ ] Move to appropriate folder
- [ ] Delete original if not needed

## Notes
*Add your notes here*

---
*Generated by FileSystemWatcher (Watcher Tier)*
'''

        filename = self.generate_filename('FILE', item['hash'][:8])
        filepath = self.needs_action / filename
        filepath.write_text(content)

        self.logger.info(f'Created action file for: {item["original_name"]}')
        return filepath
    
    def run(self, use_watchdog: bool = True):
        """Run the watcher."""
        self.logger.info(f'Watching folder: {self.watch_path}')

        if use_watchdog:
            # Try to use watchdog for real-time monitoring
            try:
                event_handler = DropFolderHandler(self)
                observer = Observer()
                observer.schedule(event_handler, str(self.watch_path), recursive=False)
                observer.start()
                self.logger.info('Watchdog observer started')
            except Exception as e:
                self.logger.warning(f'Watchdog failed: {e}. Using polling instead.')
                use_watchdog = False

        # Run the main loop (from base class or polling)
        try:
            while True:
                # Check for new files
                items = self.check_for_updates()
                self.logger.info(f'Found {len(items)} new item(s)')
                
                for item in items:
                    try:
                        self.process_file(item)
                    except Exception as e:
                        self.logger.error(f'Error processing {item.name}: {e}')
                
                time.sleep(self.check_interval)
        except KeyboardInterrupt:
            self.logger.info('FileSystemWatcher stopped by user')
        finally:
            if use_watchdog:
                observer.stop()
                observer.join()


def main():
    """Entry point for running the filesystem watcher."""
    if len(sys.argv) < 3:
        print("Usage: python filesystem_watcher.py <vault_path> <watch_path>")
        print("  vault_path: Path to your Obsidian vault")
        print("  watch_path: Path to folder to watch for new files")
        sys.exit(1)
    
    vault_path = sys.argv[1]
    watch_path = sys.argv[2]
    
    watcher = FileSystemWatcher(vault_path, watch_path)
    watcher.run()


if __name__ == '__main__':
    main()
