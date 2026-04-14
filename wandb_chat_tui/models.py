"""Data models for HiveMind Chat TUI."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List, Dict, Any


@dataclass
class Message:
    """A chat message in the hive."""
    role: str
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    model: Optional[str] = None
    tokens_used: Optional[int] = None
    latency_ms: Optional[float] = None
