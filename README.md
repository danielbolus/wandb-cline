# 🐝 HiveMind Chat TUI

A bee-themed terminal UI for W&B Model Inference - because AI should be as sweet as honey! 🍯

## Features

- 🌸 **Beautiful bee-themed colors** - Gold, amber, and cream colors inspired by honey and bees
- 👑 **Queen Bee AI** - Chat with the AI queen of the hive
- 🐝 **Worker Bee (You)** - Send messages as a busy bee
- 🏠 **Hive Settings** - Configure your connection to the W&B inference API
- 💬 **Real-time streaming** - Watch the Queen Bee generate responses
- 🍯 **Token tracking** - See "honey drops" (tokens) used per response
- ⚡ **Latency tracking** - Know how fast the bees are buzzing

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python chat.py
```

Or:

```bash
python -m wandb_chat_tui
```

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Enter | Send message 🐝 |
| Ctrl+L | Clear hive |
| Ctrl+S | Toggle hive settings |
| Ctrl+C | Buzz off (quit) |

## Themes

The UI uses a bee-inspired color palette:

- **🟡 Bee Gold** (`#FFC107`) - Primary accents and headers
- **🍯 Amber** (`#FF9800`) - Status bar and interactive elements
- **💛 Yellow** (`#FFEB3B`) - User message backgrounds
- **🥛 Cream** (`#FFF8E1`) - Chat backgrounds
- **🌸 Honey** (`#F57F17`) - Borders and decorative elements

## Requirements

- Python 3.8+
- `textual` - TUI framework
- `httpx` - HTTP client

## Credits

Built with ❤️ and 🍯 for the swarm!
