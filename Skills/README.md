# Agent Skills for AI Employee

This directory will contain the Agent Skills that implement the AI functionality as described in the requirements.

Currently, the system implements:

1. **File Monitoring Skill**: Detects new files in the Inbox folder
2. **Task Processing Skill**: Processes tasks from Needs_Action folder
3. **Dashboard Update Skill**: Updates the dashboard with recent activity
4. **Plan Generation Skill**: Creates plan files for task completion
5. **File Movement Skill**: Moves files between workflow folders

These skills are implemented through the Python scripts:
- `filesystem_watcher.py` - Implements file monitoring
- `orchestrator.py` - Implements task processing, dashboard updates, and plan generation