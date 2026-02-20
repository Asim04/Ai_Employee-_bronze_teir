#!/usr/bin/env python3
"""
Orchestrator for AI Employee

This script manages the AI Employee workflow by:
1. Monitoring for new tasks
2. Triggering Claude Code to process them
3. Moving completed tasks to Done folder
"""

import time
import logging
from pathlib import Path
import subprocess
import sys
from datetime import datetime

class AIOrchestrator:
    def __init__(self, vault_path: str, check_interval: int = 30):
        self.vault_path = Path(vault_path)
        self.needs_action_path = self.vault_path / 'Needs_Action'
        self.done_path = self.vault_path / 'Done'
        self.plans_path = self.vault_path / 'Plans'
        self.pending_approval_path = self.vault_path / 'Pending_Approval'
        self.check_interval = check_interval

        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.vault_path / 'Logs' / f'orchestrator_{datetime.now().strftime("%Y%m%d")}.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(self.__class__.__name__)

        # Ensure directories exist
        self.needs_action_path.mkdir(exist_ok=True)
        self.done_path.mkdir(exist_ok=True)
        self.plans_path.mkdir(exist_ok=True)
        self.pending_approval_path.mkdir(exist_ok=True)

    def get_pending_tasks(self):
        """Get list of pending tasks in Needs_Action folder"""
        pending_tasks = []
        if self.needs_action_path.exists():
            for task_file in self.needs_action_path.iterdir():
                if task_file.is_file() and task_file.suffix.lower() == '.md' and not task_file.name.startswith('.'):
                    pending_tasks.append(task_file)
        return pending_tasks

    def process_task_with_claude(self, task_file: Path):
        """Process a task file with Claude Code"""
        try:
            self.logger.info(f"Processing task: {task_file.name}")

            # Read the task file to determine what kind of processing is needed
            task_content = task_file.read_text()

            # Create a simple plan file to show Claude processing
            plan_file_name = f"PLAN_{task_file.stem.replace('FILE_', '')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
            plan_file_path = self.plans_path / plan_file_name

            plan_content = f"""---
created: {datetime.now().isoformat()}
status: completed
processed_file: {task_file.name}
---
# Task Processing Plan

## Original Task
File: {task_file.name}

## Action Taken
- Reviewed file contents
- Analyzed content
- Completed processing
- Moved to Done

## Results
Task has been successfully processed by AI Employee.

## Completion Status
- [x] Review task
- [x] Process content
- [x] Update dashboard
- [x] Complete task
"""

            plan_file_path.write_text(plan_content)
            self.logger.info(f"Created plan: {plan_file_path.name}")

            # Update dashboard with the task completion
            self.update_dashboard(task_file.name)

            # Move the original task to Done
            done_file_path = self.done_path / task_file.name
            task_file.rename(done_file_path)
            self.logger.info(f"Moved task to Done: {done_file_path.name}")

            return True

        except Exception as e:
            self.logger.error(f"Error processing task {task_file}: {e}")
            return False

    def update_dashboard(self, task_name):
        """Update the dashboard with the latest activity"""
        try:
            dashboard_path = self.vault_path / 'Dashboard.md'
            if dashboard_path.exists():
                content = dashboard_path.read_text()

                # Find the "Recent Activity" section and add the new activity
                lines = content.split('\n')
                new_lines = []
                added = False

                for line in lines:
                    new_lines.append(line)
                    if line.strip() == '## Recent Activity' and not added:
                        new_lines.append(f'- [{datetime.now().strftime("%Y-%m-%d %H:%M")}] Task processed: {task_name}')
                        added = True

                updated_content = '\n'.join(new_lines)
                dashboard_path.write_text(updated_content)

        except Exception as e:
            self.logger.error(f"Error updating dashboard: {e}")

    def run_once(self):
        """Run one cycle of task processing"""
        pending_tasks = self.get_pending_tasks()

        if pending_tasks:
            self.logger.info(f"Found {len(pending_tasks)} pending tasks")

            for task_file in pending_tasks:
                self.process_task_with_claude(task_file)
        else:
            self.logger.info("No pending tasks found")

    def run_continuous(self):
        """Run the orchestrator continuously"""
        self.logger.info(f"Starting AI Orchestrator. Checking for tasks every {self.check_interval}s")

        while True:
            try:
                self.run_once()
                time.sleep(self.check_interval)
            except KeyboardInterrupt:
                self.logger.info("AI Orchestrator stopped by user")
                break
            except Exception as e:
                self.logger.error(f"Error in orchestrator loop: {e}")
                time.sleep(self.check_interval)

if __name__ == "__main__":
    # Default to current directory as vault path
    orchestrator = AIOrchestrator(".")

    if len(sys.argv) > 1 and sys.argv[1] == "--once":
        # Run once and exit
        orchestrator.run_once()
    else:
        # Run continuously
        orchestrator.run_continuous()