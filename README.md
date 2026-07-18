# 🧠✨ Memora AI

**An Intelligent AI Chatbot with Contextual Memory**

Memora AI is a modular, production-quality conversational assistant built with Streamlit and Google's official Gemini SDK (`google-genai`). It maintains a live, in-memory conversation history for the duration of a session — sending the full context with every request — so it can answer natural follow-up questions the way a real conversation partner would.

---

## 📌 Project Overview

This project was built as an AI Engineering internship portfolio piece, structured with clean, layered architecture rather than a single monolithic script: configuration, Gemini integration, conversation memory, and UI rendering are each isolated into their own modules.

---

## ✨ Features

- 🔗 **Official Google GenAI SDK integration** with the Gemini model family
- 🧠 **Contextual memory** — the full conversation history is sent with every request
- 💬 **Continuous, natural conversation** with multi-turn follow-up support
- ⌨️ **Live typing effect** (streaming responses, with a simulated fallback)
- 🎨 **Modern, custom-styled UI** — soft color palette, rounded chat bubbles, avatars
- 🗑️ **Clear Conversation** button to reset memory instantly
- ⬇️ **Export conversation** as a downloadable `.txt` transcript
- 🕒 **Timestamps** on every message
- 📊 **Live session stats** — message count, character count, estimated token usage
- ✂️ **Automatic memory pruning** to keep long sessions efficient without losing recent context
- 🛡️ **Robust error handling** for missing/invalid API keys, empty prompts, rate limits, and network failures
- 📝 **Markdown & code block rendering** with syntax highlighting
- 🔒 **Secure secrets management** via `.env` (never hardcoded)

---

## 🛠️ Tech Stack

| Layer            | Technology                     |
|-------------------|---------------------------------|
| Language          | Python 3.10+                   |
| Web Framework     | Streamlit                      |
| LLM Provider      | Google Gemini (`google-genai`) |
| Config Management | `python-dotenv`                |

---

## 📁 Folder Structure

```
Memora-AI/
├── app.py                    # Entry point - orchestrates config/core/ui
├── config.py                  # Centralized constants and copy text
├── core/
│   ├── __init__.py
│   ├── gemini_client.py        # Gemini SDK integration (no Streamlit deps)
│   ├── memory.py                 # Pure conversation memory logic
│   └── utils.py                    # Token estimation, stats, TXT export
├── ui/
│   ├── __init__.py
│   ├── styles.py                    # Custom CSS
│   └── components.py                 # Pure Streamlit rendering functions
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── assets/
    └── screenshots/
```

### Architecture Notes

- **`core/`** has zero Streamlit imports — the Gemini wrapper and memory model are pure Python, making them independently testable and reusable outside Streamlit (e.g. a CLI or API version).
- **`ui/`** has zero Gemini/SDK imports — purely presentational, taking data in and rendering it.
- **`app.py`** stays thin — orchestration only, no business logic.

---

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/Memora-AI.git
   cd Memora-AI
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🔑 Environment Variables

Memora AI requires a Gemini API key, loaded securely from a `.env` file — it is **never hardcoded**.

1. Copy the example file:
   ```bash
   cp .env.example .env
   ```
2. Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).
3. Open `.env` and set:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```

> ⚠️ `.env` is listed in `.gitignore` and will never be committed to version control.

---

## ▶️ Running the Application

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints in your terminal (typically `http://localhost:8501`).

---

## 🖼️ Screenshots

_Add screenshots of the running application here to showcase the UI._

| Landing / Welcome | Conversation in Progress |
|---|---|
| `assets/screenshots/landing.png` | `assets/screenshots/chat.png` |

---

## 🔭 Future Improvements

- Persistent conversation history across sessions (database-backed)
- User authentication and multiple saved chat threads
- Support for file/image uploads as conversation context
- Voice input and text-to-speech output
- Configurable system prompts / personas
- Multi-language UI
- Unit test suite covering `core/memory.py` and `core/utils.py`

---

## 📄 License

This project is released under the [MIT License](https://opensource.org/licenses/MIT). Feel free to use it as a learning reference or a portfolio base.

---

<div align="center">

**Designed & Developed by Yumnah Abdul Wahab**

</div>
