# Personal AI Employee - Bronze Tier

## Overview
This is a Bronze Tier implementation of a Personal AI Employee that operates as an autonomous FTE (Full-Time Equivalent). The system uses Claude Code as the reasoning engine and Obsidian-style markdown files as the knowledge base.

## Architecture
- **Knowledge Base**: Obsidian vault (local markdown files)
- **Reasoning Engine**: Claude Code
- **Sensors**: Python watcher scripts monitoring system events
- **Action System**: File-based workflow for task management
- **Orchestration**: Python scripts managing the overall workflow

## Bronze Tier Features

### 1. Obsidian Vault Structure
- **Dashboard.md**: Real-time summary of system status
- **Company_Handbook.md**: Rules of engagement and operational guidelines
- **Folder Structure**:
  - `/Inbox`: Incoming files and tasks
  - `/Needs_Action`: Tasks requiring processing
  - `/Plans`: Generated action plans
  - `/Done`: Completed tasks
  - `/Pending_Approval`: Tasks requiring human approval
  - `/Logs`: System logs

### 2. File System Watcher
- Monitors `/Inbox` folder for new files
- Creates action items in `/Needs_Action` when files are detected
- Generates metadata for each detected file

### 3. Task Processing
- Orchestration system processes tasks in `/Needs_Action`
- Generates plans in `/Plans` folder
- Updates dashboard with recent activity
- Moves completed tasks to `/Done` folder

### 4. Human-in-the-Loop Safety
- Approval system for sensitive tasks
- Audit logging for all actions
- Clear task status tracking

## Setup Instructions

1. Ensure Python 3.13+ is installed
2. Clone this repository
3. Run the watcher and orchestrator scripts:

```bash
# Terminal 1: Start the file system watcher
python filesystem_watcher.py

# Terminal 2: Start the orchestrator
python orchestrator.py
```

## Usage

1. Place files in the `/Inbox` folder
2. The file system watcher will detect new files and create action requests in `/Needs_Action`
3. The orchestrator will process pending actions and create plans
4. Completed tasks are moved to the `/Done` folder
5. The dashboard is updated with recent activity

## Demo

A test file has been created in the `/Inbox` folder. When the system runs, it should:
1. Detect `test_file.txt`
2. Create a processing request in `/Needs_Action`
3. Process the request and create a plan in `/Plans`
4. Move the original file to `/Done`
5. Update the dashboard with the activity

## Security & Privacy

- All data stored locally in markdown files
- No external data transmission by default
- Credential management through environment variables
- Audit logs for all system actions

## Files Created

- `Dashboard.md` - System dashboard
- `Company_Handbook.md` - Operational guidelines
- `filesystem_watcher.py` - File system monitoring
- `orchestrator.py` - Task processing orchestration
- `Inbox/test_file.txt` - Demo test file
- `/Inbox`, `/Needs_Action`, `/Done`, `/Plans`, `/Pending_Approval`, `/Logs` - Folder structure

## Next Steps

For Silver and Gold tier enhancements, consider adding:
- Gmail watcher
- WhatsApp integration
- MCP servers for external actions
- Advanced scheduling
- Business auditing capabilities

---
*Bronze Tier - Minimum Viable Deliverable*