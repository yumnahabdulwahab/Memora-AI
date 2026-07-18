"""
Memora AI - Application Entry Point
======================================

Thin orchestration layer that wires together configuration, the Gemini
integration (``core.gemini_client``), conversation memory (``core.memory``),
and UI rendering (``ui.components``). No business logic lives here.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

import streamlit as st

from config import (
    AI_AVATAR,
    APP_TAGLINE,
    APP_TITLE,
    DEFAULT_MODEL,
    PAGE_ICON,
)
from core.gemini_client import (
    build_contents,
    create_client,
    friendly_error_message,
    generate_response,
    is_sdk_available,
    load_api_key,
)
from core.memory import ROLE_MODEL, ROLE_USER, append_message, clear_history, prune_history, remove_last_message
from ui.components import (
    render_chat_history,
    render_client_error,
    render_footer,
    render_header,
    render_missing_key_notice,
    render_missing_sdk_notice,
    render_sidebar,
    render_user_message,
    render_welcome,
)
from ui.styles import CUSTOM_CSS


# ==========================================================================
# Session State
# ==========================================================================

def init_session_state() -> None:
    """Initialize all session state variables used across the app."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "selected_model" not in st.session_state:
        st.session_state.selected_model = DEFAULT_MODEL


@st.cache_resource(show_spinner=False)
def get_cached_client(api_key: str):
    """Create and cache a Gemini client for the given API key."""
    return create_client(api_key)


# ==========================================================================
# Chat Handling
# ==========================================================================

def handle_user_input(client, model: str, user_prompt: str) -> None:
    """Process a new user message: store it, call Gemini, store the reply."""
    prompt = user_prompt.strip()
    if not prompt:
        st.warning("Please enter a message before sending.")
        return

    st.session_state.messages = append_message(st.session_state.messages, ROLE_USER, prompt)
    st.session_state.messages = prune_history(st.session_state.messages)

    render_user_message(prompt, st.session_state.messages[-1]["timestamp"])

    with st.chat_message(ROLE_MODEL, avatar=AI_AVATAR):
        placeholder = st.empty()
        with st.spinner("Memora is thinking..."):
            contents = build_contents(st.session_state.messages)
            try:
                reply_text = generate_response(
                    client, model, contents, on_update=lambda text: placeholder.markdown(text)
                )
            except RuntimeError as exc:
                placeholder.error(str(exc), icon="⚠️")
                st.session_state.messages = remove_last_message(st.session_state.messages)
                return

        st.caption(datetime.now().strftime("%H:%M"))

    st.session_state.messages = append_message(st.session_state.messages, ROLE_MODEL, reply_text)
    st.session_state.messages = prune_history(st.session_state.messages)


def handle_clear() -> None:
    """Reset the conversation memory and rerun the app."""
    st.session_state.messages = clear_history()
    st.rerun()


# ==========================================================================
# Main Application
# ==========================================================================

def main() -> None:
    st.set_page_config(
        page_title=f"{APP_TITLE} | {APP_TAGLINE}",
        page_icon=PAGE_ICON,
        layout="centered",
        initial_sidebar_state="expanded",
    )

    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    init_session_state()

    api_key: Optional[str] = load_api_key()

    st.session_state.selected_model = render_sidebar(
        api_key_present=bool(api_key),
        history=st.session_state.messages,
        selected_model=st.session_state.selected_model,
        on_clear=handle_clear,
    )

    render_header()

    if not is_sdk_available():
        render_missing_sdk_notice()
        render_footer()
        return

    if not api_key:
        render_missing_key_notice()
        render_footer()
        return

    try:
        client = get_cached_client(api_key)
    except Exception as exc:  # noqa: BLE001
        render_client_error(friendly_error_message(exc))
        render_footer()
        return

    if not st.session_state.messages:
        render_welcome()

    render_chat_history(st.session_state.messages)

    user_prompt = st.chat_input("Message Memora AI...")
    if user_prompt is not None:
        handle_user_input(client, st.session_state.selected_model, user_prompt)

    render_footer()


if __name__ == "__main__":
    main()
