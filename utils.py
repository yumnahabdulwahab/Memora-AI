"""
Memora AI - Conversation Memory
=================================

Pure, framework-agnostic conversation-memory logic. This module has no
Streamlit dependency by design: it operates on plain lists of message
dicts and returns new state rather than mutating global/session objects
directly. This keeps it trivially unit-testable and reusable outside a
Streamlit context (e.g. a CLI or API version of Memora AI).

The UI layer (``app.py``) is responsible for storing the returned lists
in ``st.session_state``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List

from config import KEEP_RECENT_MESSAGES, MAX_HISTORY_MESSAGES

ROLE_USER = "user"
ROLE_MODEL = "model"


# ==========================================================================
# Data Model
# ==========================================================================

@dataclass
class ChatMessage:
    """A single turn in the conversation history."""

    role: str
    text: str
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%H:%M"))

    def to_dict(self) -> Dict[str, str]:
        """Serialize to a plain dict for storage in session state."""
        return {"role": self.role, "text": self.text, "timestamp": self.timestamp}

    @staticmethod
    def from_dict(data: Dict[str, str]) -> "ChatMessage":
        """Reconstruct a ChatMessage from a stored dict."""
        return ChatMessage(role=data["role"], text=data["text"], timestamp=data["timestamp"])


# ==========================================================================
# Pure History Operations
# ==========================================================================

def new_history() -> List[Dict[str, str]]:
    """Return an empty conversation history."""
    return []


def append_message(history: List[Dict[str, str]], role: str, text: str) -> List[Dict[str, str]]:
    """
    Return a new history list with a message appended.

    A new list is returned (rather than mutating ``history`` in place) to
    keep the function's behavior predictable and side-effect-free for
    callers and tests.
    """
    message = ChatMessage(role=role, text=text)
    return [*history, message.to_dict()]


def clear_history() -> List[Dict[str, str]]:
    """Return a fresh, empty conversation history."""
    return new_history()


def prune_history(
    history: List[Dict[str, str]],
    max_messages: int = MAX_HISTORY_MESSAGES,
    keep_recent: int = KEEP_RECENT_MESSAGES,
) -> List[Dict[str, str]]:
    """
    Keep conversation history from growing unbounded.

    When ``history`` exceeds ``max_messages`` entries, the oldest messages
    are dropped while the ``keep_recent`` most recent messages are
    preserved, retaining enough context for coherent replies while
    bounding memory and request payload size.
    """
    if len(history) > max_messages:
        return history[-keep_recent:]
    return history


def remove_last_message(history: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """
    Return a new history with the last message removed.

    Used to roll back an unanswered user turn if response generation
    fails, keeping the stored history consistent with what was actually
    exchanged with the model.
    """
    if not history:
        return history
    return history[:-1]
