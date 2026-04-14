#!/usr/bin/env python3
"""🐝 HiveMind Chat TUI - A bee-themed terminal UI for W&B model inference."""

import os
import httpx
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Container
from textual.widgets import Input, Button, Header, Footer

from .models import Message
from .widgets import ChatView, SettingsPanel, StatusBar


class HiveMindChatTUI(App):
    """HiveMind Chat TUI Application - Where the bees buzz with AI."""
    
    CSS_PATH = "app.tcss"
    
    BINDINGS = [
        Binding("ctrl+c", "quit", "Buzz Off", show=True),
        Binding("ctrl+l", "clear", "Clear Hive", show=True),
        Binding("ctrl+s", "toggle_settings", "Hive Settings", show=True),
        Binding("enter", "send", "Send", show=False),
    ]
    
    def __init__(self, **kwargs):
        self.settings_visible = True
        self.is_generating = False
        super().__init__(**kwargs)
    
    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield StatusBar()
        
        self.settings_panel = SettingsPanel(id="settings-panel")
        yield self.settings_panel
        
        with Container(id="chat-container"):
            self.chat_view = ChatView(id="chat-view")
            yield self.chat_view
        
        with Horizontal(id="input-area"):
            self.input_widget = Input(
                placeholder="🌸 Type your message and press Enter to buzz...",
                id="message-input"
            )
            yield self.input_widget
            yield Button("🐝 Send", variant="primary", id="send-btn")
        
        yield Footer()

    def on_mount(self) -> None:
        self.title = "🐝 HiveMind Inference Chat 🍯"
        self.sub_title = "Buzzing with W&B AI magic"
        
        status_bar = self.query_one(StatusBar)
        status_bar.model = self.settings_panel.get_settings().get("model", "")
        status_bar.status = "🔴 Hive Ready"
        
        welcome_msg = Message(
            role="assistant",
            content="""🐝 **Welcome to HiveMind!** 🍯

Buzz into the hive and chat with our Queen Bee AI!

To get started:
1. 🏠 Enter your W&B credentials in the hive settings above
2. 🌸 Click "Test" to check the hive connection
3. 💬 Type your message below and press Enter

**Shortcuts:** Enter=Send Message 💌 | Ctrl+L=Clear Hive | Ctrl+S=Toggle Settings | Ctrl+C=Buzz Off

How can this busy bee help you today? 🌸""",
            model="system"
        )
        self.chat_view.add_message(welcome_msg)
        self.input_widget.focus()
    
    def action_toggle_settings(self) -> None:
        self.settings_visible = not self.settings_visible
        settings = self.query_one("#settings-panel", SettingsPanel)
        if self.settings_visible:
            settings.styles.display = "block"
        else:
            settings.styles.display = "none"
    
    def action_clear(self) -> None:
        self.chat_view.clear_chat()
    
    def action_send(self) -> None:
        self.send_message()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "message-input":
            self.send_message()
    
    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "send-btn":
            self.send_message()
        elif event.button.id == "test-connection":
            self.run_worker(self.test_connection(), exclusive=True)
        elif event.button.id == "save-settings":
            self.save_settings()
    
    def send_message(self) -> None:
        if self.is_generating:
            return
        
        message_text = self.input_widget.value.strip()
        if not message_text:
            return
        
        self.input_widget.value = ""
        
        user_msg = Message(role="user", content=message_text)
        self.chat_view.add_message(user_msg)
        
        self.is_generating = True
        self.run_worker(self.generate_response(message_text), exclusive=True)
    
    async def generate_response(self, user_message: str) -> None:
        import time
        settings = self.settings_panel.get_settings()
        status_bar = self.query_one(StatusBar)
        
        if not settings.get("api_key"):
            error_msg = Message(
                role="assistant",
                content="🚫 **Hive Warning:** Please set your W&B API key in settings!",
                model="error"
            )
            self.app.call_from_thread(self.chat_view.add_message, error_msg)
            self.is_generating = False
            return
        
        status_bar.status = "🟡 Collecting nectar..."
        start_time = time.time()
        
        try:
            messages = []
            if settings.get("system_prompt"):
                messages.append({"role": "system", "content": settings["system_prompt"]})
            messages.extend(self.chat_view.get_history()[:-1])
            messages.append({"role": "user", "content": user_message})
            
            headers = {
                "Authorization": f"Bearer {settings['api_key']}",
                "Content-Type": "application/json",
            }
            
            payload = {
                "model": settings["model"],
                "messages": messages,
                "max_tokens": settings.get("max_tokens", 4096),
                "temperature": settings.get("temperature", 0.7),
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{settings['url'].rstrip('/')}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=120.0
                )
                response.raise_for_status()
                data = response.json()
                
                content = data["choices"][0]["message"]["content"]
                tokens_used = data.get("usage", {}).get("total_tokens")
                
        except httpx.HTTPStatusError as e:
            content = f"🚫 **HTTP Error {e.response.status_code}:**\n```\n{e.response.text}\n```"
            tokens_used = None
        except Exception as e:
            content = f"🚫 **Hive Error:** {str(e)}"
            tokens_used = None
        
        latency_ms = (time.time() - start_time) * 1000
        
        assistant_msg = Message(
            role="assistant",
            content=content,
            model=settings["model"],
            tokens_used=tokens_used,
            latency_ms=latency_ms
        )
        
        self.app.call_from_thread(self.chat_view.add_message, assistant_msg)
        status_bar.status = "🟢 Hive Active"
        self.is_generating = False
    
    def save_settings(self) -> None:
        settings = self.settings_panel.get_settings()
        os.environ["WANDB_INFERENCE_URL"] = settings["url"]
        os.environ["WANDB_API_KEY"] = settings["api_key"]
        os.environ["WANDB_MODEL"] = settings["model"]
        
        status_bar = self.query_one(StatusBar)
        status_bar.model = settings["model"]
        self.notify("🍯 Hive settings saved!", severity="information")
    
    async def test_connection(self) -> None:
        settings = self.settings_panel.get_settings()
        status_bar = self.query_one(StatusBar)
        
        if not settings.get("api_key"):
            self.notify("🚫 Please enter an API key first!", severity="error")
            return
        
        status_bar.status = "🟡 Checking hive..."
        
        try:
            headers = {
                "Authorization": f"Bearer {settings['api_key']}",
                "Content-Type": "application/json",
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{settings['url'].rstrip('/')}/models",
                    headers=headers,
                    timeout=10.0
                )
                response.raise_for_status()
                data = response.json()
                
                models = data.get("data", [])
                model_names = [m.get("id", "unknown") for m in models[:5]]
                
                msg = f"🐝 Hive connection successful! Available queens: {', '.join(model_names)}"
                self.notify(msg, severity="information", timeout=10)
                status_bar.status = "🟢 Hive Active"
                
        except Exception as e:
            self.notify(f"🚫 Connection failed: {str(e)}", severity="error")
            status_bar.status = "🔴 Hive Offline"


def main():
    app = HiveMindChatTUI()
    app.run()


if __name__ == "__main__":
    main()
