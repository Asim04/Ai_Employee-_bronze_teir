#!/usr/bin/env python3
"""
File System Watcher for AI Employee

This script monitors the /Inbox folder for new files and moves them to /Needs_Action
for processing by the AI Employee.
"""

import time
import logging
from pathlib import Path
import shutil
from datetime import datetime

class FileSystemWatcher:
    def __init__(self, vault_path: str, check_interval: int = 10):
        self.vault_path = Path(vault_path)
        self.inbox_path = self.vault_path / 'Inbox'
        self.needs_action_path = self.vault_path / 'Needs_Action'
        self.check_interval = check_interval

        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.vault_path / 'Logs' / f'watcher_{datetime.now().strftime("%Y%m%d")}.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(self.__class__.__name__)

        # Ensure directories exist
        self.inbox_path.mkdir(exist_ok=True)
        self.needs_action_path.mkdir(exist_ok=True)

    def check_for_new_files(self):
        """Check for new files in the Inbox folder"""
        new_files = []
        if self.inbox_path.exists():
            for file_path in self.inbox_path.iterdir():
                if file_path.is_file() and not file_path.name.startswith('.'):
                    new_files.append(file_path)
        return new_files

    def process_new_file(self, file_path: Path):
        """Process a new file by creating a markdown wrapper if needed and moving to Needs_Action"""
        try:
            # Create metadata for the file
            file_size = file_path.stat().st_size
            file_ext = file_path.suffix
            file_name = file_path.name

            # Create a markdown file with metadata
            timestamp = datetime.now().isoformat()
            action_file_name = f"FILE_{file_name.replace('.', '_')}.md"
            action_file_path = self.needs_action_path / action_file_name

            action_content = f"""---
type: file_drop
original_name: {file_name}
size: {file_size}
received: {timestamp}
status: pending
priority: medium
---

## File Processing Request

A new file has been dropped in the inbox:

- **Original File**: {file_name}
- **Size**: {file_size} bytes
- **Type**: {file_ext if file_ext else 'unknown'}
- **Received**: {timestamp}

## Suggested Actions
- [ ] Review file contents
- [ ] Determine appropriate action
- [ ] Process or delegate as needed
"""

            # Write the action file
            action_file_path.write_text(action_content)
            self.logger.info(f"Created action file: {action_file_path.name}")

            # If the original file is not a markdown file, also copy it to Needs_Action
            if file_ext.lower() != '.md':
                copied_file_path = self.needs_action_path / file_name
                shutil.copy2(file_path, copied_file_path)
                self.logger.info(f"Copied original file: {copied_file_path.name}")

            # Remove the original file from Inbox
            file_path.unlink()
            self.logger.info(f"Processed file from inbox: {file_name}")

        except Exception as e:
            self.logger.error(f"Error processing file {file_path}: {e}")

    def run(self):
        """Main run loop"""
        self.logger.info(f"Starting FileSystemWatcher. Checking {self.inbox_path} every {self.check_interval}s")

        while True:
            try:
                new_files = self.check_for_new_files()
                for file_path in new_files:
                    self.process_new_file(file_path)

                time.sleep(self.check_interval)

            except KeyboardInterrupt:
                self.logger.info("FileSystemWatcher stopped by user")
                break
            except Exception as e:
                self.logger.error(f"Error in main loop: {e}")
                time.sleep(self.check_interval)

if __name__ == "__main__":
    # Default to current directory as vault path
    watcher = FileSystemWatcher(".")
    watcher.run()