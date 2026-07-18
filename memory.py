"""
Memora AI - Gemini Client
==========================

All interaction with the official Google Gemini SDK (``google-genai``) is
isolated to this module. Nothing here touches Streamlit — it is pure,
testable integration logic: load credentials, build request payloads,
generate responses (streaming with a graceful fallback), and translate raw
SDK exceptions into professional, user-facing messages.
"""

from __future__ import annotations

import os
import time
from typing import Callable, Dict, List, Optional

from dotenv import load_dotenv

from config import ENV_API_KEY_NAME, TYPING_STEP_CHUNKS, TYPING_STEP_DELAY

try:
    from google import genai
    from google.genai.errors import APIError
except ImportError:  # pragma: no cover - surfaced to the user via the UI layer
    genai = None  # type: ignore[assignment]
    APIError = Exception  # type: ignore[assignment, misc]


# ==========================================================================
# SDK Availability
# ==========================================================================

def is_sdk_available() -> bool:
    """Return True if the google-genai package is installed."""
    return genai is not None


# ==========================================================================
# Credentials & Client
# ==========================================================================

def load_api_key() -> Optional[str]:
    """Load the Gemini API key from the environment / .env file."""
    load_dotenv()
    return os.getenv(ENV_API_KEY_NAME)


def create_client(api_key: str) -> "genai.Client":
    """
    Construct a Gemini API client for the given key.

    Callers are expected to cache the result (e.g. via
    ``st.cache_resource``) since client construction should happen once
    per API key, not once per request.
    """
    if genai is None:
        raise RuntimeError("The google-genai package is not installed.")
    return genai.Client(api_key=api_key)


# ==========================================================================
# Request Construction
# ==========================================================================

def build_contents(messages: List[Dict[str, str]]) -> List[Dict]:
    """
    Convert internal chat history into the Gemini API 'contents' format.

    Each stored message is a dict with at least ``role`` ("user" or
    "model") and ``text`` keys. The Gemini SDK expects a list of
    ``{"role": ..., "parts": [{"text": ...}]}`` objects.
    """
    return [
        {
            "role": "user" if message["role"] == "user" else "model",
            "parts": [{"text": message["text"]}],
        }
        for message in messages
    ]


# ==========================================================================
# Error Translation
# ==========================================================================

def friendly_error_message(exc: Exception) -> str:
    """Translate a low-level exception into professional, user-facing text."""
    message = str(exc).lower()

    if any(token in message for token in ("api key", "permission", "unauthenticated", "401")):
        return (
            "Your Gemini API key appears to be invalid or unauthorized. "
            "Please double-check the GEMINI_API_KEY value in your .env file."
        )
    if any(token in message for token in ("quota", "rate", "429")):
        return "Rate limit reached. Please wait a moment before sending another message."
    if any(token in message for token in ("timeout", "network", "connection", "dns")):
        return (
            "A network error occurred while reaching Gemini. "
            "Please check your internet connection and try again."
        )
    if any(token in message for token in ("not found", "404")):
        return "The selected model is currently unavailable. Try choosing a different model from the sidebar."

    return "Something went wrong while generating a response. Please try again in a moment."


# ==========================================================================
# Typing Effect (fallback for non-streaming responses)
# ==========================================================================

def simulate_typing(text: str, on_update: Callable[[str], None]) -> None:
    """
    Simulate a typing effect by progressively revealing ``text``.

    ``on_update`` is called with the growing substring at each step; the
    caller (UI layer) decides how to render it (e.g. a Streamlit
    placeholder). Used as a fallback when the installed SDK version does
    not support native response streaming.
    """
    if not text:
        on_update("")
        return

    step = max(1, len(text) // TYPING_STEP_CHUNKS)
    displayed = ""
    for i in range(0, len(text), step):
        displayed = text[: i + step]
        on_update(displayed + "▌")
        time.sleep(TYPING_STEP_DELAY)
    on_update(text)


# ==========================================================================
# Response Generation
# ==========================================================================

def generate_response(
    client: "genai.Client",
    model: str,
    contents: List[Dict],
    on_update: Callable[[str], None],
) -> str:
    """
    Request a response from Gemini, streaming it progressively.

    ``on_update`` is invoked with the growing response text as it arrives
    (or via a simulated typing effect if the SDK response object doesn't
    support streaming). Raises ``RuntimeError`` with a friendly message on
    any failure.

    Returns the final, complete response text.
    """
    try:
        stream = client.models.generate_content_stream(model=model, contents=contents)
        full_text = ""
        for chunk in stream:
            piece = getattr(chunk, "text", "") or ""
            full_text += piece
            on_update(full_text + "▌")
        on_update(full_text)

        if not full_text.strip():
            raise ValueError("Gemini returned an empty response.")
        return full_text

    except AttributeError:
        # Installed SDK version doesn't expose generate_content_stream;
        # fall back to a single request with a simulated typing effect.
        response = client.models.generate_content(model=model, contents=contents)
        full_text = getattr(response, "text", "") or ""
        simulate_typing(full_text, on_update)

        if not full_text.strip():
            raise ValueError("Gemini returned an empty response.")
        return full_text

    except APIError as exc:
        raise RuntimeError(friendly_error_message(exc)) from exc
    except Exception as exc:  # noqa: BLE001 - intentionally broad, surfaced as a friendly message
        raise RuntimeError(friendly_error_message(exc)) from exc
