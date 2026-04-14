"""Widget components for HiveMind Chat TUI."""
import os
from typing import List, Dict, Any, Optional
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll, Container
from textual.reactive import reactive
from textual.widgets import (
    Static,
    Label,
    Input,
    Button,
    Markdown,
)

from .models import Message


class MessageWidget(Static):
    """Widget to display a chat message in the hive."""
    
    BEE_ICONS = {
        "user": "🐝",    # Worker bee
        "assistant": "👑",  # Queen bee
        "system": "🏠",   # Hive
    }
    
    def __init__(self, message: Message, **kwargs):
        self.message = message
        super().__init__(**kwargs)
    
    def compose(self) -> ComposeResult:
        with Container(classes=f"message-container {self.message.role}"):
            if self.message.role == "user":
                yield Label(f"[b]{self.BEE_ICONS['user']} You[/b]", classes="message-header user-header")
            else:
                header_text = f"[b]{self.BEE_ICONS['assistant']} Queen Bee[/b]"
                if self.message.model:
                    header_text += f" [dim]({self.message.model})[/dim]"
                yield Label(header_text, classes="message-header assistant-header")
            
            yield Markdown(self.message.content, classes="message-content")
            
            meta_parts = [f"⏰ {self.message.timestamp.strftime('%H:%M:%S')}"]
            if self.message.tokens_used:
                meta_parts.append(f"🍯 {self.message.tokens_used} drops")
            if self.message.latency_ms:
                meta_parts.append(f"⚡ {self.message.latency_ms:.0f}ms")
            
            yield Label(" • ".join(meta_parts), classes="message-meta")


class ChatView(VerticalScroll):
    """Scrollable view for hive messages."""
    
    def __init__(self, **kwargs):
        self.messages: List[Message] = []
        super().__init__(**kwargs)
    
    def add_message(self, message: Message) -> None:
        self.messages.append(message)
        msg_widget = MessageWidget(message)
        self.mount(msg_widget)
        self.scroll_end(animate=False)
    
    def clear_chat(self) -> None:
        self.messages.clear()
        self.remove_children()
    
    def get_history(self) -> List[Dict[str, str]]:
        return [
            {"role": msg.role, "content": msg.content}
            for msg in self.messages
        ]


class SettingsPanel(Container):
    """Hive settings panel for configuring the chat."""
    
    DEFAULT_CSS = """
    SettingsPanel {
        width: 100%;
        height: auto;
        padding: 1;
        border: round $primary;
        background: $surface;
    }
    """
    
    def __init__(self, **kwargs):
        self.inference_url = os.getenv("WANDB_INFERENCE_URL", "https://api.wandb.ai/inference/v1")
        self.api_key = os.getenv("WANDB_API_KEY", "")
        self.model = os.getenv("WANDB_MODEL", "claude-3-5-sonnet-20241022")
        super().__init__(**kwargs)
    
    def compose(self) -> ComposeResult:
        yield Label("[b]🏠 Hive Settings 🍯[/b]", classes="settings-title")
        
        with Horizontal(classes="setting-row"):
            yield Label("Hive URL:", classes="setting-label")
            self.url_input = Input(value=self.inference_url, id="url-input")
            yield self.url_input
        
        with Horizontal(classes="setting-row"):
            yield Label("🐝 Key:", classes="setting-label")
            self.key_input = Input(value=self.api_key, password=True, id="key-input")
            yield self.key_input
        
        with Horizontal(classes="setting-row"):
            yield Label("Queen Model:", classes="setting-label")
            self.model_input = Input(value=self.model, id="model-input")
            yield self.model_input
            
            yield Label("🍯 Drops:", classes="setting-label")
            self.max_tokens_input = Input(value="4096", id="max-tokens-input")
            yield self.max_tokens_input
        
        with Horizontal(classes="setting-row"):
            yield Label("Buzz:", classes="setting-label")
            self.temp_input = Input(value="0.7", id="temp-input")
            yield self.temp_input
            
            yield Label("System:", classes="setting-label")
            self.system_input = Input(value="You are a helpful AI assistant.", id="system-input")
            yield self.system_input
        
        with Horizontal(classes="button-row"):
            yield Button("🍯 Save", variant="primary", id="save-settings")
            yield Button("🌸 Test", variant="default", id="test-connection")
    
    def get_settings(self) -> Dict[str, Any]:
        return {
            "url": self.url_input.value,
            "api_key": self.key_input.value,
            "model": self.model_input.value,
            "max_tokens": int(self.max_tokens_input.value or "4096"),
            "temperature": float(self.temp_input.value or "0.7"),
            "system_prompt": self.system_input.value,
        }


class StatusBar(Static):
    """Status bar showing hive connection and queen info."""
    
    status = reactive("🔴 Hive Ready")
    model = reactive("")
    
    def render(self) -> str:
        parts = [f"{self.status}"]
        if self.model:
            parts.append(f"Queen: {self.model}")
        return " | ".join(parts)
