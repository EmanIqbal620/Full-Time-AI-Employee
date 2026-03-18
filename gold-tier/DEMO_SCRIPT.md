# 🎬 Demo Video Recording Script

## Hackathon 0: AI Employee - Bronze Tier

**Target Duration:** 5-10 minutes  
**Recording Format:** Screen capture with voiceover  

---

## 📋 Pre-Recording Checklist

### Environment Setup

- [ ] Clean desktop (remove personal files)
- [ ] Close unnecessary applications
- [ ] Set terminal to large font
- [ ] Enable dark mode (optional, looks professional)
- [ ] Test microphone audio quality
- [ ] Close notifications (Do Not Disturb mode)

### Technical Setup

- [ ] OBS Studio / Loom / ScreenFlow ready
- [ ] Resolution: 1920x1080 (1080p)
- [ ] Frame rate: 30 fps
- [ ] Audio: Clear, no background noise
- [ ] Test recording with 30-second sample

### Project Setup

- [ ] Terminal open to `bronze-tier/` folder
- [ ] Virtual environment activated
- [ ] Obsidian vault ready to open
- [ ] Test files prepared in `file_drop/` folder

---

## 📹 Video Outline

| Section | Duration | Content |
|---------|----------|---------|
| Introduction | 1 min | Project overview |
| Setup Demo | 2 min | Installation & configuration |
| File Watcher | 2 min | Live file detection demo |
| TUI Dashboard | 2 min | Interactive UI showcase |
| AI Processing | 2 min | Claude Code in action |
| Security | 1 min | Credential handling |
| Conclusion | 1 min | Summary & close |

---

## 🎬 Recording Script

### Section 1: Introduction (0:00 - 1:00)

**Visual:** Title slide or project README

**Script:**
> "Hi, I'm Eman Iqbal, and welcome to my Hackathon 0 submission: AI Employee - Bronze Tier.
>
> This is a **local-first, agent-driven, human-in-the-loop** automation system that acts as your personal autonomous FTE.
>
> Built with Claude Code and Obsidian, it watches for incoming tasks, processes them using AI, and maintains complete audit trails.
>
> Let me show you how it works."

**Key Points to Mention:**
- Project name: AI Employee
- Tier: Bronze
- Core technologies: Claude Code, Obsidian, Python
- Local-first architecture

---

### Section 2: Setup Demo (1:00 - 3:00)

**Visual:** Terminal showing installation steps

**Script:**
> "Let's start with the setup process. First, I'll navigate to the bronze-tier folder.
>
> ```bash
> cd hackathon-0/bronze-tier
> ```
>
> All Python dependencies are listed in requirements.txt:
>
> ```bash
> pip install -r requirements.txt
> ```
>
> The project uses environment variables for configuration. Here's the .env.example file:
>
> ```bash
> cat .env.example
> ```
>
> Notice that sensitive values are templated - users fill in their own credentials.
>
> Now let's open the Obsidian vault..."

**Actions:**
1. Show `requirements.txt`
2. Show `.env.example`
3. Open Obsidian with `AI_Employee_Vault`
4. Briefly show folder structure

**Key Points:**
- Easy setup with pip
- Environment-based configuration
- Obsidian integration

---

### Section 3: File Watcher Demo (3:00 - 5:00)

**Visual:** Split screen - terminal running watcher + file explorer

**Script:**
> "Now for the magic. I'll start the FileSystem Watcher.
>
> ```bash
> python watchers/filesystem_watcher.py ./AI_Employee_Vault ./file_drop
> ```
>
> The watcher is now monitoring the file_drop folder. Let me drop a test file:
>
> ```bash
> echo "Process this invoice for payment" > file_drop/invoice_task.txt
> ```
>
> Watch what happens..."

**Actions:**
1. Start watcher in terminal
2. Create test file in file_drop/
3. Show watcher detecting file
4. Navigate to `Needs_Action/` folder
5. Show newly created action file

**Expected Output:**
```
2026-03-18 10:30:00 - New file detected: invoice_task.txt
2026-03-18 10:30:00 - Created action file: FILE_abc123_invoice_task.txt
2026-03-18 10:30:00 - Copied to Inbox: invoice_task.txt
```

**Key Points:**
- Real-time file detection
- Automatic action file creation
- Unique task ID generation
- Files copied to Inbox

---

### Section 4: TUI Dashboard (5:00 - 7:00)

**Visual:** Terminal running TUI dashboard

**Script:**
> "The AI Employee includes a beautiful TUI Dashboard for monitoring all activity.
>
> ```bash
> python orchestrator.py ./AI_Employee_Vault --tui
> ```
>
> As you can see, the dashboard shows:
> - Inbox items waiting to be processed
> - Tasks in Needs_Action
> - Recently completed items
> - System statistics
>
> The color-coded indicators make it easy to see what needs attention."

**Actions:**
1. Start TUI dashboard
2. Point out different sections
3. Show task counts
4. Demonstrate keyboard shortcuts (if available)

**Key Points:**
- Professional terminal UI
- Real-time status updates
- Color-coded priorities
- Easy to monitor workflow

---

### Section 5: AI Processing (7:00 - 9:00)

**Visual:** Terminal showing orchestrator processing tasks

**Script:**
> "Now let's see the AI agent in action. I'll run the orchestrator to process pending tasks.
>
> ```bash
> python orchestrator.py ./AI_Employee_Vault
> ```
>
> The orchestrator reads tasks from Needs_Action and triggers Claude Code.
>
> Claude Code reads the task, creates a plan, executes it, and moves the file to Done.
>
> Let's check the Done folder to see the completed task..."

**Actions:**
1. Run orchestrator
2. Show task processing output
3. Navigate to `Done/` folder
4. Open completed task file
5. Show AI-generated content

**Expected Output:**
```
2026-03-18 10:35:00 - Processing: FILE_abc123_invoice_task.txt
2026-03-18 10:35:00 - Status: pending → processing
2026-03-18 10:36:30 - Claude Code completed task
2026-03-18 10:36:30 - Status: processing → done
2026-03-18 10:36:30 - Moved to Done/ folder
```

**Key Points:**
- Claude Code integration
- Task lifecycle tracking
- Automatic file movement
- Complete audit trail

---

### Section 6: Security (9:00 - 10:00)

**Visual:** Show .gitignore and SECURITY_DISCLOSURE.md

**Script:**
> "Security is built into every layer of AI Employee.
>
> All credentials are stored in .env files that are never committed to Git.
>
> ```bash
> git check-ignore -v .env
> git check-ignore -v credentials.json
> git check-ignore -v token.json
> ```
>
> The project includes multiple layers of .gitignore protection.
>
> A comprehensive SECURITY_DISCLOSURE.md documents all security practices.
>
> No hardcoded secrets. No exposed credentials. Local-first processing."

**Actions:**
1. Show `.gitignore` file
2. Run `git check-ignore` commands
3. Open `SECURITY_DISCLOSURE.md`
4. Highlight key security features

**Key Points:**
- Multi-layer git ignore
- Environment-based config
- No hardcoded secrets
- Security documentation

---

### Section 7: Conclusion (10:00 - 10:30)

**Visual:** Project README or title slide

**Script:**
> "To summarize, AI Employee Bronze Tier delivers:
>
> ✅ A working FileSystem Watcher
> ✅ Claude Code integration for task processing
> ✅ Complete folder structure with Inbox, Needs_Action, and Done
> ✅ Professional TUI Dashboard
> ✅ Security-first architecture
>
> All Bronze Tier requirements are met and tested.
>
> The project is ready for deployment and includes comprehensive documentation.
>
> Thank you for watching! The GitHub repository and demo files are available for review."

**Key Points:**
- All requirements met
- Production-ready system
- Complete documentation
- Security best practices

---

## 🎥 Recording Tips

### Audio Quality

- Speak clearly and at moderate pace
- Use a good microphone if available
- Record in a quiet room
- Avoid typing loudly during recording

### Visual Quality

- Use 1080p resolution minimum
- Ensure terminal text is readable (14pt+ font)
- Keep mouse movements smooth
- Use cursor highlighting if available

### Pacing

- Don't rush through sections
- Pause briefly between sections
- Allow time for viewers to absorb information
- Practice once before recording

### Mistakes

- If you make a small mistake, pause and continue
- Re-record sections if needed
- Edit out long pauses or errors

---

## 🛠️ Recording Tools

### Recommended Software

| Tool | Platform | Price |
|------|----------|-------|
| **OBS Studio** | All | Free |
| **Loom** | Web | Free tier |
| **ScreenFlow** | macOS | $149 |
| **Camtasia** | All | $249 |

### OBS Settings

```
Video:
- Base Resolution: 1920x1080
- Output Resolution: 1920x1080
- FPS: 30

Audio:
- Sample Rate: 48kHz
- Channels: Stereo

Output:
- Format: MP4
- Video Bitrate: 6000 Kbps
- Audio Bitrate: 192 Kbps
```

---

## 📊 Demo Files to Prepare

### Test Files

Create these files before recording:

```bash
# file_drop/demo_task.txt
echo "Review and summarize this document" > file_drop/demo_task.txt

# file_drop/invoice_task.txt
echo "Process invoice INV-2026-001 for payment" > file_drop/invoice_task.txt

# file_drop/email_task.txt
echo "Draft a reply to the client inquiry" > file_drop/email_task.txt
```

### Expected Outputs

Have these folders ready to show:
- `AI_Employee_Vault/Inbox/`
- `AI_Employee_Vault/Needs_Action/`
- `AI_Employee_Vault/Done/`
- `AI_Employee_Vault/Logs/`

---

## ✅ Post-Recording Checklist

### Video Editing

- [ ] Trim start and end
- [ ] Remove long pauses
- [ ] Add section titles (optional)
- [ ] Add background music (optional, low volume)

### Quality Check

- [ ] Audio is clear throughout
- [ ] Video is sharp and readable
- [ ] All sections are covered
- [ ] Duration is 5-10 minutes

### Upload

- [ ] Upload to YouTube (unlisted) or Loom
- [ ] Get shareable link
- [ ] Test link works
- [ ] Add link to README.md

---

## 📋 Submission Checklist

After recording:

- [ ] Demo video uploaded
- [ ] Video link added to README.md
- [ ] Video link added to TIER_DECLARATION.md
- [ ] All submission files ready
- [ ] GitHub repository is public (or judge access granted)

---

## 🎯 Key Messages to Emphasize

1. **Local-First** - All processing happens on user's machine
2. **Human-in-the-Loop** - All actions require approval
3. **Security-First** - No credentials committed
4. **Production-Ready** - Tested and documented
5. **Bronze Tier Complete** - All requirements met

---

**Good luck with your submission! 🏆**

*Remember: Quality over speed. Take your time to create a clear, professional demo.*
