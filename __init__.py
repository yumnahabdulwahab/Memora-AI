"""
Memora AI - Styles
===================

All custom CSS lives in this single module as an injectable string, kept
entirely separate from rendering logic and business logic so visual design
can be iterated on without touching anything else.
"""

from __future__ import annotations

CUSTOM_CSS: str = """
<style>
    #MainMenu, footer, header {visibility: hidden;}

    .stApp {
        background: linear-gradient(180deg, #f7f8fc 0%, #eef1f8 100%);
    }

    .memora-hero {
        text-align: center;
        padding: 1.75rem 1rem 1.25rem 1rem;
    }
    .memora-hero .logo {
        font-size: 2.75rem;
        margin-bottom: 0.25rem;
    }
    .memora-hero h1 {
        font-size: 2.1rem;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(90deg, #6C63FF, #8F7BFF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .memora-hero .tagline {
        font-size: 1.02rem;
        color: #5b5f76;
        font-weight: 500;
        margin-top: 0.15rem;
    }
    .memora-hero .description {
        max-width: 640px;
        margin: 0.6rem auto 0 auto;
        color: #767a91;
        font-size: 0.92rem;
        line-height: 1.5;
    }

    .memora-welcome {
        background: #ffffff;
        border: 1px solid #e7e8f3;
        border-radius: 16px;
        padding: 1.1rem 1.4rem;
        margin: 0.5rem 0 1.25rem 0;
        box-shadow: 0 4px 18px rgba(108, 99, 255, 0.06);
    }

    [data-testid="stChatMessage"] {
        border-radius: 18px;
        padding: 0.4rem 0.2rem;
        margin-bottom: 0.35rem;
    }

    section[data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #ececf5;
    }
    section[data-testid="stSidebar"] .stButton button {
        border-radius: 10px;
        font-weight: 600;
    }

    .stButton button {
        border-radius: 10px;
    }

    .memora-footer {
        text-align: center;
        padding: 1.25rem 0 0.5rem 0;
        margin-top: 1.5rem;
        border-top: 1px solid #e7e8f3;
        color: #8b8fa3;
        font-size: 0.85rem;
    }

    .memora-stat {
        background: #f6f5ff;
        border-radius: 12px;
        padding: 0.55rem 0.75rem;
        margin-bottom: 0.5rem;
        font-size: 0.85rem;
        color: #4b4f66;
    }

    .memora-badge {
        display: inline-block;
        background: #edeaff;
        color: #6C63FF;
        border-radius: 999px;
        padding: 0.15rem 0.65rem;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.02em;
        margin-bottom: 0.5rem;
    }
</style>
"""
