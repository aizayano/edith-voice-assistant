# E.D.I.T.H. — AI Voice Assistant

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-green.svg)](https://www.python.org/)

A lightweight Windows voice assistant powered by OpenAI-compatible LLM endpoints (optional—works offline without an API key) and Microsoft Edge neural TTS (`edge-tts`).

```mermaid
flowchart LR
    A[Voice Input] --> B[Speech-to-Text]
    B --> C{Wake Word}
    C -->|Awake| D[Intent Parser]
    D --> E[Windows / Web / LLM]
    E --> F[Edge-TTS]
    F --> G[Audio Output]
```

## Features

- **Wake Word Detection** — Activates on *"Hey EDITH"* or *"EDITH"* and returns to standby on *"Go to sleep"*.
- **Universal LLM Support** — Works with OpenAI, OpenRouter, Groq, Together AI, DeepSeek, or local Ollama via `.env`.
- **Neural Voice Output** — Natural speech synthesis via `edge-tts` and `pygame`.
- **Windows Automation** — Launch system apps, desktop software, websites, control volume, lock/restart PC, and clean temp files.
- **System Telemetry** — Voice queries for CPU, RAM, storage, and battery status.
- **Utilities** — Timestamped screenshots (`assets/Screenshots/`), voice-dictated Notepad notes, weather (`wttr.in`), Wikipedia, YouTube, and DuckDuckGo search.

## Setup

**Requirements:** Windows 10/11 (64-bit), Python 3.10+ (added to `PATH`), microphone & speakers, and internet access (for speech recognition, Edge-TTS, and cloud LLMs).

```cmd
git clone https://github.com/aizayano/edith-voice-assistant.git
cd edith-voice-assistant
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your provider details (skip if using offline commands only):

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://openrouter.ai/api/v1
MODEL_ID=meta-llama/llama-3.3-70b-instruct:free
```

### Provider Examples

| Provider | `OPENAI_BASE_URL` | Example `MODEL_ID` |
| :--- | :--- | :--- |
| **OpenRouter** | `https://openrouter.ai/api/v1` | `meta-llama/llama-3.3-70b-instruct:free` |
| **OpenAI** | `https://api.openai.com/v1` | `gpt-4o-mini` |
| **Groq** | `https://api.groq.com/openai/v1` | `llama-3.3-70b-versatile` |
| **DeepSeek** | `https://api.deepseek.com/v1` | `deepseek-chat` |
| **Ollama (Local)** | `http://localhost:11434/v1` | `llama3` *(use `OPENAI_API_KEY=ollama`)* |

## Run

```cmd
venv\Scripts\activate
python Edith.py
```

## Voice Commands

| Category | Examples |
| :--- | :--- |
| **Wake / Sleep** | `"Hey EDITH"`, `"Go to sleep"` |
| **Web & Apps** | `"Open YouTube"`, `"Open GitHub"`, `"Open VS Code"`, `"Launch Terminal"`, `"Open Task Manager"` |
| **System** | `"CPU usage"`, `"RAM usage"`, `"Battery level"`, `"Volume up"`, `"Mute sound"`, `"Lock PC"`, `"Clean temp files"` |
| **Utilities** | `"Take a screenshot"`, `"Take a note"`, `"Weather in <city>"`, `"Time"`, `"Date"`, `"Wikipedia <query>"` |
| **Chat & Fun** | `"Tell me a joke"`, `"Flip a coin"`, `"Roll a dice"`, `"Explain <topic>"` |

## Customization

Edit `Edith.py` to tweak:
- **`SITES` / `APPS` / `UWP_APPS`** — Add your own website shortcuts or desktop app paths.
- **`play_edge_audio`** — Change the Edge-TTS voice (e.g. `en-US-AvaNeural`, `en-US-JennyNeural`, `en-GB-SoniaNeural`).
- **`conversation_history`** — Customize the system prompt and personality.

## Troubleshooting

- **`python` or `pip` not recognized:** Re-run the Python installer and enable **Add Python to PATH**.
- **Microphone / PyAudio error:** Set your default recording device in Windows **Settings → System → Sound → Input**.
- **API key errors:** Confirm `.env` exists and `OPENAI_API_KEY` is valid.

## License

[MIT](LICENSE)
