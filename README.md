# 🕶️ E.D.I.T.H. — Stark Tech AI Voice Assistant

[![Author](https://img.shields.io/badge/Author-Aizayano-blue.svg)](https://github.com/aizayano)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-green.svg)](https://www.python.org/)

> **E.D.I.T.H.** (*Even Dead, I'm The Hero*) is a lightweight, voice-activated AI assistant inspired by Tony Stark's tactical AI system passed down to Peter Parker in Marvel's Cinematic Universe. Powered by universal OpenAI-compatible LLM endpoints and Microsoft Edge-TTS neural voice synthesis, E.D.I.T.H. executes desktop app automation, hardware telemetry monitoring, web navigation, automated note-taking, screenshot captures, and hands-free conversational intelligence.

---

## 📌 Table of Contents
- [✨ Key Features](#-key-features)
- [🏗️ System Architecture & How It Works](#️-system-architecture--how-it-works)
- [💻 Prerequisites & System Requirements](#-prerequisites--system-requirements)
- [🚀 Step-by-Step Installation Guide (Beginner Friendly)](#-step-by-step-installation-guide-beginner-friendly)
- [🔑 Environment Setup (`.env`)](#-environment-setup-env)
- [🌐 Changing AI Providers & Models](#-changing-ai-providers--models)
- [🛠️ Code Customization Guide](#️-code-customization-guide)
  - [1. Add Custom Websites](#1-add-custom-websites)
  - [2. Add Custom Desktop Apps](#2-add-custom-desktop-apps)
  - [3. Add System / Windows Commands](#3-add-system--windows-commands)
  - [4. Change Voice & TTS Accent](#4-change-voice--tts-accent)
  - [5. Change Wake Word & Personality](#5-change-wake-word--personality)
- [⚡ How to Run EDITH on Your PC](#-how-to-run-edith-on-your-pc)
  - [One-Click Windows Launcher (`run_edith.bat`)](#one-click-windows-launcher-run_edithbat)
- [📁 Git & Assets Directory Management](#-git--assets-directory-management)
- [🗣️ Supported Voice Commands](#️-supported-voice-commands)
- [❓ Troubleshooting & FAQ](#-troubleshooting--faq)
- [👤 Author & Credits](#-author--credits)

---

## ✨ Key Features

- 🧠 **Universal LLM Intelligence (Optional)**: Connects to OpenAI, OpenRouter, Groq, Together AI, DeepSeek, or local Ollama using standard OpenAI-compatible API schemas. EDITH runs 100% standalone offline if no API key is provided!
- 🗣️ **Ultra-Realistic Voice Output**: Leverages `edge-tts` (Microsoft Edge Neural Voices) for zero-latency, human-like speech output.
- 🎯 **Wake Word Detection**: Stays on standby and activates instantly when you say *"Hey EDITH"* or *"EDITH"*.
- 🖥️ **Windows OS Automation**: Open system apps (Terminal, Task Manager, Settings, Calculator, Paint), desktop software (VS Code, Brave, Telegram, VLC), or any website.
- 📊 **Real-time Hardware Monitoring**: Query CPU usage, RAM memory consumption, storage space, and laptop battery level with voice commands.
- 📸 **Automatic Screenshot Capture**: Capture your screen instantly with timestamped PNG outputs saved to `assets/Screenshots/`.
- 📝 **Automated Note Taking**: Open Notepad and dictate notes directly using your voice.
- 🧹 **Temp File Cleaning**: Wipe junk system temporary files on command to free up space.
- 🌤️ **Live Weather & Web Searches**: Query live weather for any city worldwide via `wttr.in`, perform YouTube searches, or search DuckDuckGo.

---

## 🏗️ System Architecture & How It Works

EDITH uses an asynchronous multi-stage execution pipeline designed for zero friction and high speed:

```mermaid
flowchart TD
    A[🎤 User Voice Input] -->|Microphone Audio| B(Speech Recognition Engine)
    B -->|Google Speech-to-Text| C{Wake Word Check}
    
    C -->|Not Awake| D["Standby Mode / Listen for 'Activate Assistant'"]
    D --> B
    
    C -->|Awake| E[Core Intent Parser]
    
    E -->|System / OS Commands| F[Windows Automation Engine]
    E -->|Web Navigation| G[Browser & URL Router]
    E -->|File / Text Operations| H[Notepad & File I/O Engine]
    E -->|General AI Query| I[OpenAI Compatible LLM API]
    
    F --> J[System Response Text]
    G --> J
    H --> J
    I --> J
    
    J --> K[Microsoft Edge TTS Neural Voice]
    K -->|Saved to assets/temp_edith.mp3| L[PyGame Audio Player]
    L -->|🔊 Voice Output| M[Speaker Output]
```

### Component Breakdown

| Component | Technology / Library | Purpose |
| :--- | :--- | :--- |
| **Speech Recognition** | `speech_recognition` | Converts spoken microphone input into text using Google Speech Recognition API. |
| **LLM Engine** | `openai` SDK | Connects to any OpenAI-compatible API endpoint for natural language intelligence. |
| **Voice Synthesis** | `edge_tts` + `pygame` | Generates neural text-to-speech audio and streams playback seamlessly. |
| **System Automation** | `psutil`, `pyautogui`, `keyboard`, `subprocess` | Performs screenshot captures, system metric reads, volume toggles, and app launches. |
| **Environment Management** | `python-dotenv` | Safely reads API keys and configuration parameters from `.env`. |

---

## 💻 Prerequisites & System Requirements

Before running EDITH, ensure your Windows PC has the following installed:

1. **Windows 10 or Windows 11** (64-bit).
2. **Python 3.10 or Higher**: Download from [python.org](https://www.python.org/downloads/).
   
> [!IMPORTANT]
> **CRITICAL STEP FOR NON-PYTHON USERS**:
> When installing Python, you **MUST** check the box that says **"Add python.exe to PATH"** on the very first screen of the installer! If you skip this, Windows will not recognize `python` or `pip` commands in Terminal.

3. **Microphone & Speakers/Headphones**: A working sound input/output device.
4. **Internet Connection**: Required for speech recognition, LLM queries, and Edge-TTS synthesis.

---

## 🚀 Step-by-Step Installation Guide (Beginner Friendly)

Follow these simple steps to set up EDITH on your PC:

### Step 1: Download or Clone the Repository
Click the green **Code** button on GitHub and select **Download ZIP**, or run in command prompt:
```cmd
git clone https://github.com/aizayano/edith-voice-assistant.git
cd edith-voice-assistant
```

### Step 2: Open Command Prompt in Project Folder
Open your project directory in File Explorer, click on the address bar at the top, type `cmd`, and hit **Enter**.

### Step 3: Create a Virtual Environment (Recommended)
Creating a virtual environment ensures EDITH's dependencies do not conflict with other software on your PC:
```cmd
python -m venv venv
```

### Step 4: Activate the Virtual Environment
Run the activation script:
```cmd
venv\Scripts\activate
```
*(You will see `(venv)` appear at the beginning of your command prompt line).*

### Step 5: Install Project Dependencies
Run the following command to automatically install all required packages:
```cmd
pip install -r requirements.txt
```

---

## 🔑 Environment Setup (`.env`)

1. Locate the file named `.env.example` in the project folder.
2. Make a copy of `.env.example` and rename the copy to `.env`.
3. Open `.env` in Notepad or any text editor and fill in your API key and target model:

```env
OPENAI_API_KEY=your_actual_api_key_here
OPENAI_BASE_URL=https://openrouter.ai/api/v1
MODEL_ID=meta-llama/llama-3.3-70b-instruct:free
```

---

## 🌐 Changing AI Providers & Models

EDITH uses standard OpenAI client syntax, allowing you to switch between cloud providers or run local offline models seamlessly by updating `.env`:

> [!TIP]
> You do **NOT** need to edit `Edith.py` to change providers or models. Simply update `OPENAI_BASE_URL` and `MODEL_ID` in your `.env` file!

### Popular Provider Configurations

| Provider | `OPENAI_BASE_URL` | Example `MODEL_ID` | Notes |
| :--- | :--- | :--- | :--- |
| **OpenRouter (Recommended)** | `https://openrouter.ai/api/v1` | `meta-llama/llama-3.3-70b-instruct:free` | Offers hundreds of free and paid models. |
| **OpenAI (Official)** | `https://api.openai.com/v1` | `gpt-4o-mini` or `gpt-4o` | Requires standard OpenAI API key. |
| **Groq (Ultra Fast)** | `https://api.groq.com/openai/v1` | `llama-3.3-70b-versatile` | Blazing fast responses. |
| **Together AI** | `https://api.together.xyz/v1` | `meta-llama/Llama-3-70b-chat-hf` | High performance open-weights models. |
| **DeepSeek** | `https://api.deepseek.com/v1` | `deepseek-chat` or `deepseek-reasoner` | Direct DeepSeek API integration. |
| **Ollama (Local Offline)** | `http://localhost:11434/v1` | `llama3` or `qwen2.5` | 100% Free & offline (Use `OPENAI_API_KEY=ollama`). |

---

## 🛠️ Code Customization Guide

You can easily customize EDITH's shortcuts, software paths, commands, and voice by editing dictionary mappings in [Edith.py](file:///d:/Dev/Workspaces/SpaceGravity/Project/Edith/Edith.py).

### 1. Add Custom Websites
To make EDITH open new websites, add entries to the `SITES` dictionary around line 49 in `Edith.py`:

```python
SITES = {
    "stack overflow": "https://stackoverflow.com",
    "netflix": "https://netflix.com",
    "linkedin": "https://linkedin.com",
    # Add your own site shortcuts here:
    "my portfolio": "https://mywebsite.com"
}
```
*Voice command*: `"Open stack overflow"` or `"Launch my portfolio"`.

---

### 2. Add Custom Desktop Apps
To open programs installed on your PC, add them to the `APPS` dictionary around line 73 in `Edith.py`:

```python
# Define path to program executable
DISCORD_PATH = os.path.join(USER_PROFILE, r"AppData\Local\Discord\Update.exe --processStart Discord.exe")
SPOTIFY_PATH = os.path.join(USER_PROFILE, r"AppData\Roaming\Spotify\Spotify.exe")

APPS = {
    "discord": DISCORD_PATH,
    "spotify": SPOTIFY_PATH,
    "music": SPOTIFY_PATH
}
```
*Voice command*: `"Open spotify"` or `"Launch discord"`.

---

### 3. Add System / Windows Commands
For built-in Windows software or UWP applications, update `UWP_APPS` around line 95 in `Edith.py`:

```python
UWP_APPS = {
    "wordpad": "write",
    "control panel": "control",
    "snipping tool": "snippingtool"
}
```
*Voice command*: `"Open control panel"`.

---

### 4. Change Voice & TTS Accent
EDITH uses Microsoft Edge Neural TTS voices. To change the voice or language, edit `play_edge_audio` around line 127 in `Edith.py`:

```python
async def play_edge_audio(text: str) -> None:
    communicate = edge_tts.Communicate(text, "en-US-AvaNeural")
```

**Popular Voice Identifiers:**
- `en-US-AvaNeural` (Female - US Expressive / Default)
- `en-US-JennyNeural` (Female - US Natural)
- `en-GB-SoniaNeural` (Female - British Accent)

---

### 5. Change Wake Word & Personality

- **Wake Word**: To change the activation keyword, modify line 204 in `Edith.py`:
  ```python
  if "hey edith" in wake_command:
      is_awake = True
  ```

- **Personality & System Prompt**: Edit `conversation_history` around line 45 in `Edith.py` to change how EDITH behaves or addresses you.

---

## ⚡ How to Run EDITH on Your PC

### Method 1: Standard Command Line Execution
1. Open Command Prompt in the project directory.
2. Activate your virtual environment: `venv\Scripts\activate`
3. Launch EDITH:
   ```cmd
   python Edith.py
   ```

---

### One-Click Windows Launcher (`run_edith.bat`)
For non-Python users who want a double-click desktop shortcut:

1. Create a new file in the project folder named `run_edith.bat`.
2. Paste the following batch script into `run_edith.bat`:

```bat
@echo off
title EDITH Voice Assistant Launcher
echo Starting EDITH AI Assistant...
cd /d "%~dp0"
call venv\Scripts\activate
python Edith.py
pause
```
3. Double-click `run_edith.bat` anytime to launch EDITH instantly without typing commands!

---

## 📁 Git & Assets Directory Management

The project repository includes an `assets/` directory designed for runtime storage:

```
edith-voice-assistant/
├── assets/
│   ├── Screenshots/
│   │   └── .gitkeep
│   ├── .gitkeep
│   ├── read_this.txt
│   └── temp_edith.mp3 (Ignored by Git)
├── .env.example
├── .gitignore
├── Edith.py
├── LICENSE
├── README.md
└── requirements.txt
```

### ❓ Do I need to git push the `assets/` folder?
> **YES!** You should git push the `assets/` folder structure containing `.gitkeep` files. 

**How Git Tracking Works in this Repository:**
- `.gitkeep` files inside `assets/` and `assets/Screenshots/` ensure Git tracks the empty folder structure when cloned on a new PC.
- Temporary files generated at runtime (such as `temp_edith.mp3` and captured screenshots `capture_*.png`) are automatically ignored by `.gitignore` to keep your Git repository clean and lightweight.
- If you wish to showcase screenshots in your README, save your image files in `assets/Screenshots/demo.png` and commit them explicitly.

---

## 🗣️ Supported Voice Commands

| Category | Voice Command Example | Action |
| :--- | :--- | :--- |
| 🔑 **Wake / Sleep** | `"Hey EDITH"` / `"EDITH"` / `"Go to sleep"` | Wakes EDITH up or puts her on standby. |
| 🌐 **Web Applications** | `"Open YouTube"`, `"Launch ChatGPT"`, `"Open GitHub"` | Opens URL in browser. |
| 💻 **System Apps** | `"Open Chrome"`, `"Open WhatsApp"`, `"Open VS Code"`, `"Launch Terminal"`, `"Open Task Manager"` | Opens desktop, browser, or UWP system app. |
| 📊 **Hardware Status** | `"CPU usage"`, `"RAM usage"`, `"Battery level"`, `"System status"` | Reports live hardware performance metrics. |
| 📸 **Utilities** | `"Take a screenshot"`, `"Take a note"`, `"Volume up"`, `"Mute sound"`, `"Minimize all"`, `"Lock PC"` | Captures screen, notes, volume control, window minimization, PC lock. |
| 🧹 **Maintenance** | `"Clean temp files"`, `"Clear cache"`, `"My IP"`, `"Restart PC"` | Wipes system temp files, reports network IP, or restarts PC. |
| 🌤️ **Information** | `"Weather in <city>"`, `"Time"`, `"Date"`, `"Who are you"`, `"What can you do"`, `"Wikipedia <query>"` | Fetches weather, date/time, identity, capabilities, or Wikipedia. |
| 🎲 **Fun & Games** | `"Tell me a joke"`, `"Flip a coin"`, `"Roll a dice"`, `"Motivate me"` | Returns offline jokes, coin toss, dice roll, or motivational quote. |
| 🤖 **AI & Chat** | `"Hello"`, `"How are you"`, `"Good night"`, `"Explain <topic>"` | Responds natively or queries configured LLM cloud API. |

---

## ❓ Troubleshooting & FAQ

### Q1: `python` or `pip` is not recognized as an internal or external command.
> **Fix**: Python was installed without checking "Add python.exe to PATH". Re-run the Python installer, select **Modify**, and check **Add Python to PATH**.

### Q2: SpeechRecognition error or PyAudio missing.
> **Fix**: Ensure your microphone is plugged in and set as default recording device in Windows Settings (`Settings > System > Sound > Input`).

### Q3: `OPENAI_API_KEY is not set` error when starting.
> **Fix**: Ensure you copied `.env.example` to `.env` and added a valid API key.

### Q4: Which browser does EDITH use to open websites?
> **Answer**: EDITH automatically opens websites and search queries in your default system browser (Chrome, Edge, Brave, Firefox) using Python's standard `webbrowser` module.

---

## 👤 Author & Credits

Designed and developed with ❤️ by **[Aizayano](https://github.com/aizayano)**.

- **GitHub Profile**: [@aizayano](https://github.com/aizayano)
- **Repository**: [edith-voice-assistant](https://github.com/aizayano/edith-voice-assistant)
- **License**: [MIT License](LICENSE)

<p align="center">
  <i>If you find E.D.I.T.H. helpful or cool, please consider giving this repository a ⭐️ star!</i>
</p>
