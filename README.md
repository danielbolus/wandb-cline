# W&B Inference Chat TUI

A Claude-like Terminal User Interface (TUI) for interacting with W&B Model Inference.

![W&B Chat TUI](https://img.shields.io/badge/W%26B-Chat_TUI-blue?style=for-the-badge&logo=wandb)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)

## Features

- 🎨 **Claude-like Interface**: Beautiful terminal UI inspired by Claude's interface
- 💬 **Real-time Chat**: Send messages and receive streaming responses
- ⚙️ **Configurable Settings**: Set URL, API Key, Model, temperature, max tokens, and system prompt
- 🧪 **Connection Testing**: Test your API connection before chatting
- 📝 **Message History**: Full conversation history with metadata
- ⌨️ **Keyboard Shortcuts**: Quick access to common actions

## Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

Requirements:
- `textual>=0.52.0`
- `httpx>=0.25.0`
- Python 3.8+

## Usage

### Quick Start

```bash
# Run the TUI
python chat.py

# Or run as a module
python -m wandb_chat_tui

# With environment variables
export WANDB_INFERENCE_URL="https://api.wandb.ai/inference/v1"
export WANDB_API_KEY="your-api-key"
export WANDB_MODEL="claude-3-5-sonnet-20241022"
python chat.py
```

### Setting Up

1. **Enter W&B Credentials**: In the settings panel at the top, enter:
   - **URL**: Your W&B inference endpoint (e.g., `https://api.wandb.ai/inference/v1`)
   - **API Key**: Your W&B API key
   - **Model**: The model to use (e.g., `claude-3-5-sonnet-20241022`)
   - **Max Tokens**: Maximum response length (default: 4096)
   - **Temperature**: Sampling temperature (default: 0.7)
   - **System Prompt**: System instructions for the model

2. **Test Connection**: Click the "🧪 Test" button to verify your credentials work

3. **Start Chatting**: Type your message in the input box at the bottom and press Enter

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Enter` | Send message |
| `Ctrl+L` | Clear chat history |
| `Ctrl+S` | Toggle settings panel |
| `Ctrl+C` | Quit the application |

### Project Structure

```
wandb_chat_tui/
├── __init__.py      # Package initialization
├── app.py           # Main application logic
├── app.tcss         # Terminal CSS styling
├── models.py        # Data models (Message dataclass)
└── widgets.py       # Custom UI widgets

chat.py              # Entry point script
requirements.txt     # Python dependencies
```

## Troubleshooting

### No module named 'textual'
```bash
pip install textual>=0.52.0
```

### Connection failed
- Verify your API key is correct
- Check the inference URL is accessible
- Ensure your W&B account has inference access

### Import errors
```bash
# Run from project root
cd /Users/danielbolus/.cline/worktrees/baf93/wandb cline
python chat.py
```

## License

MIT
