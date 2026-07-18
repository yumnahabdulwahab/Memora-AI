"""
Memora AI - Configuration
==========================

Centralized, single-source-of-truth constants used across the application.
Nothing here performs I/O or imports Streamlit/Gemini directly; this module
is pure configuration so it can be imported anywhere without side effects.
"""

from __future__ import annotations

# --------------------------------------------------------------------------
# Branding & Copy
# --------------------------------------------------------------------------

APP_TITLE: str = "Memora AI"
APP_TAGLINE: str = "An Intelligent AI Chatbot with Contextual Memory"
APP_DESCRIPTION: str = (
    "Memora AI is a conversational assistant that remembers the flow of "
    "your discussion in real time. Ask a question, follow up naturally, "
    "and watch it keep track of the full context — just like talking to "
    "someone who was actually listening."
)
FOOTER_TEXT: str = "Designed &amp; Developed by <b>Yumnah Abdul Wahab</b>"
PAGE_ICON: str = "🧠"

# --------------------------------------------------------------------------
# Gemini Models
# --------------------------------------------------------------------------

AVAILABLE_MODELS: list[str] = [
    "gemini-3.5-flash",
    "gemini-3.1-flash-lite",
    "gemini-3.1-pro-preview",
]
DEFAULT_MODEL: str = AVAILABLE_MODELS[0]

# --------------------------------------------------------------------------
# Avatars
# --------------------------------------------------------------------------

USER_AVATAR: str = "🙂"
AI_AVATAR: str = "🧠"

# --------------------------------------------------------------------------
# Memory / Pruning
# --------------------------------------------------------------------------

# When the stored message count exceeds this threshold, the oldest messages
# are dropped, keeping KEEP_RECENT_MESSAGES most recent ones for context.
MAX_HISTORY_MESSAGES: int = 40
KEEP_RECENT_MESSAGES: int = 30

# --------------------------------------------------------------------------
# Token Estimation
# --------------------------------------------------------------------------

# Rough heuristic (not exact tokenization) used purely for the sidebar's
# "estimated tokens" stat.
CHARS_PER_TOKEN_ESTIMATE: int = 4

# --------------------------------------------------------------------------
# Typing Effect
# --------------------------------------------------------------------------

# Delay (seconds) between chunks when simulating a typing effect for SDK
# versions/responses that don't support native streaming.
TYPING_STEP_DELAY: float = 0.012
TYPING_STEP_CHUNKS: int = 80  # number of visual "steps" the effect renders in

# --------------------------------------------------------------------------
# Environment
# --------------------------------------------------------------------------

ENV_API_KEY_NAME: str = "GEMINI_API_KEY"
