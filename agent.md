# ModClaude - Local Coding Assistant

A terminal-based coding assistant powered by Ollama (local LLM), inspired by Claude Code.

## Project Info

- **Location:** `/home/krunal/modclaude/`
- **Language:** Python
- **LLM Backend:** Ollama (`llama3.2:3b`)
- **GPU:** NVIDIA GTX 1650 (4GB VRAM)

---

## Goal

Build a CLI coding assistant that can:
- Chat with memory (remembers conversation)
- Read and understand code files
- Edit files based on instructions
- Execute shell commands
- Understand git context
- Scan entire projects
- Stream responses word by word
- Display beautiful terminal output

---

## Core Features

| Feature | Description | Status |
|---|---|---|
| Chat with Memory | Interactive conversation that remembers context | Pending |
| File Reading | Read and understand code files | Pending |
| File Editing | Modify files based on instructions | Pending |
| Shell Execution | Run terminal commands and return output | Pending |
| Streaming Output | Word by word response like Claude | Pending |
| Syntax Highlighting | Beautiful code display in terminal | Pending |
| Git Integration | git status, diff, log, branches | Pending |
| Project Scanner | Read entire folder/project structure | Pending |

---

## Project Structure

```
/home/krunal/modclaude/
├── agent.md              # Project documentation (this file)
├── main.py               # Entry point
├── cli.py                # CLI commands
├── agent.py              # Core LLM logic + tool calling
├── tools/
│   ├── __init__.py
│   ├── file_reader.py    # File reading tool
│   ├── file_editor.py    # File editing tool
│   ├── shell.py          # Shell execution tool
│   └── git_tools.py      # Git integration tool
├── memory/
│   ├── __init__.py
│   └── history.py        # Conversation memory
├── utils/
│   ├── __init__.py
│   └── display.py        # Rich terminal output
└── requirements.txt      # Dependencies
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| `ollama` | Talk to local LLM |
| `click` | Build CLI commands |
| `rich` | Beautiful terminal output |
| `prompt_toolkit` | Interactive input |
| `gitpython` | Git integration |

---

## Build Plan (Step by Step)

- [ ] Step 1 — Setup project structure + `requirements.txt`
- [ ] Step 2 — Build basic chat with memory
- [ ] Step 3 — Add file reading tool
- [ ] Step 4 — Add shell execution tool
- [ ] Step 5 — Add file editing tool
- [ ] Step 6 — Add Git integration tool
- [ ] Step 7 — Add project scanner
- [ ] Step 8 — Add streaming output
- [ ] Step 9 — Add rich/beautiful UI
- [ ] Step 10 — Test everything together

---

## How Tool Calling Works

```
User asks a question
        ↓
LLM decides if it needs a tool
        ↓
LLM outputs tool request (JSON)
        ↓
Python code runs the actual tool
        ↓
Result sent back to LLM
        ↓
LLM answers with full context
```

---

## Git Integration Details

- `git status` — show changed files
- `git diff` — show exact changes
- `git log` — recent commits
- `git branch` — current branch info
- Auto-reads git context before editing files

---

## Notes

- Keep models small (3B) to avoid slowing down the machine
- GTX 1650 has 4GB VRAM — don't load models larger than 4GB
- Streaming is important for good UX
- Always show which tool is being used (transparent like Claude Code)
