# ModClaude

A terminal-based AI coding assistant powered by Ollama, inspired by Claude Code. Runs entirely on your local machine — no cloud, no API keys, no cost.

---

## Features

- **Chat with Memory** — Remembers the full conversation context
- **File Reading** — Read and understand code files
- **File Editing** — Modify files based on your instructions
- **Shell Execution** — Run terminal commands and see output
- **Git Integration** — Understand git status, diff, log, and branches
- **Project Scanner** — Analyze entire codebases with Graphify knowledge graphs
- **Streaming Output** — Word by word response like Claude
- **Beautiful UI** — Syntax highlighted, rich terminal output

---

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) installed and running
- NVIDIA GPU recommended (GTX 1650 or better)

---

## Installation

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Pull the LLM model
ollama pull llama3.2:3b
```

---

## Usage

```bash
# Start the assistant
python main.py
```

### Commands

| Command | Description |
|---|---|
| `exit` | Quit ModClaude |
| `reset` | Clear conversation memory |

---

## Project Structure

```
modclaude/
├── main.py               # Entry point
├── cli.py                # CLI commands
├── agent.py              # Core LLM logic + tool calling
├── tools/
│   ├── file_reader.py    # File reading tool
│   ├── file_editor.py    # File editing tool
│   ├── shell.py          # Shell execution tool
│   └── git_tools.py      # Git integration tool
├── memory/
│   └── history.py        # Conversation memory
├── utils/
│   └── display.py        # Rich terminal output
├── requirements.txt      # Dependencies
└── agent.md              # Project documentation
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| [Ollama](https://ollama.com) | Local LLM backend |
| [Click](https://click.palletsprojects.com) | CLI framework |
| [Rich](https://github.com/Textualize/rich) | Terminal UI |
| [Prompt Toolkit](https://github.com/prompt-toolkit/python-prompt-toolkit) | Interactive input |
| [GitPython](https://gitpython.readthedocs.io) | Git integration |
| [Graphify](https://github.com/safishamsi/graphify) | Knowledge graph for codebases |

---

## How Tool Calling Works

```
User input
    ↓
Add to conversation history
    ↓
Send to local LLM via Ollama
    ↓
LLM needs a tool?
    ├── Yes → run tool → send result back to LLM
    └── No  → print answer
    ↓
Save response to history
    ↓
Wait for next input
```

---

## Recommended Models

| Model | VRAM | Best For |
|---|---|---|
| `llama3.2:3b` | ~2GB | General use, fast |
| `deepseek-coder:6.7b` | ~4GB | Coding tasks |
| `mistral:7b` | ~4GB | General + coding |

---

## License

MIT License — free to use, modify, and distribute.
