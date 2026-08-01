import os
import re
import subprocess
import datetime
import psutil
import ctypes
import asyncio
import pygame
import wikipedia
import speech_recognition as sr
import edge_tts
import keyboard
import pyautogui
import requests
import shutil
import urllib.parse
import time
import webbrowser
import random
import socket
from typing import Optional
from dotenv import load_dotenv
from openai import OpenAI

# Project base paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(BASE_DIR, "assets", "Screenshots")
TEMP_AUDIO_PATH = os.path.join(BASE_DIR, "assets", "temp_edith.mp3")
READ_THIS_PATH = os.path.join(BASE_DIR, "assets", "read_this.txt")

# Ensure required assets directory exists
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

# Common System App Paths
USER_PROFILE = os.environ.get('USERPROFILE', r'C:\Users\Default')
VSCODE_PATH = os.path.join(USER_PROFILE, r"AppData\Local\Programs\Microsoft VS Code\Code.exe")
TELEGRAM_PATH = os.path.join(USER_PROFILE, r"AppData\Roaming\Telegram Desktop\Telegram.exe")
VLC_PATH = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CHROME_X86_PATH = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"

# Resolve Chrome executable path dynamically
RESOLVED_CHROME = CHROME_PATH if os.path.exists(CHROME_PATH) else (CHROME_X86_PATH if os.path.exists(CHROME_X86_PATH) else "chrome")

load_dotenv() 

# OpenAI Compatible API Setup (Optional - Graceful Fallback to Standalone Mode)
api_key = os.environ.get("OPENAI_API_KEY")
base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
model_id = os.environ.get("MODEL_ID", "gpt-4o-mini")

ai_client: Optional[OpenAI] = None

if not api_key:
    print("[Notice]: OPENAI_API_KEY is not configured in your '.env' file.")
    print("[Notice]: EDITH is running in Standalone / Offline mode with built-in voice capabilities.")
else:
    try:
        ai_client = OpenAI(api_key=api_key, base_url=base_url)
        print("[Info]: OpenAI AI engine initialized successfully.")
    except Exception as e:
        print(f"[Warning]: Could not initialize OpenAI Client: {e}. Running in Standalone mode.")
        ai_client = None

pygame.mixer.init()

current_date = datetime.datetime.now().strftime("%B %d, %Y")
conversation_history = [
    {
        "role": "system", 
        "content": f"You are Edith, a highly advanced, intelligent female AI assistant. Today is {current_date}. Speak in concise, warm, natural English. Address the user naturally as 'Sir' or 'Boss'. Maintain a witty, confident, helpful, and Jarvis-like personality. NEVER use markdown formatting, asterisks, bullet points, bolding, or emojis in your spoken responses."
    }
]

# Standard popular websites
SITES = {
    "google": "https://google.com",
    "youtube": "https://youtube.com",
    "chat gpt": "https://chatgpt.com",
    "gemini": "https://gemini.google.com",
    "deep seek": "https://chat.deepseek.com",
    "github": "https://github.com",
    "wikipedia": "https://wikipedia.org",
    "instagram": "https://instagram.com",
    "x": "https://x.com",
    "twitter": "https://x.com",
    "linkedin": "https://linkedin.com",
    "reddit": "https://reddit.com",
    "amazon": "https://amazon.com",
    "stack overflow": "https://stackoverflow.com",
    "whatsapp web": "https://web.whatsapp.com"
}

# Standard desktop applications
APPS = {
    "chrome": RESOLVED_CHROME,
    "chrome browser": RESOLVED_CHROME,
    "google chrome": RESOLVED_CHROME,
    "whatsapp": "whatsapp:",
    "whatsapp app": "whatsapp:",
    "visual studio code": VSCODE_PATH,
    "vs code": VSCODE_PATH,
    "code": VSCODE_PATH,
    "telegram": TELEGRAM_PATH,
    "tg": TELEGRAM_PATH,
    "vlc media player": VLC_PATH,
    "vlc": VLC_PATH
}

# Standard built-in Windows UWP applications & tools
UWP_APPS = {
    "whatsapp": "whatsapp:",
    "whatsapp app": "whatsapp:",
    "chrome": "start chrome",
    "explorer": "explorer",
    "file explorer": "explorer",
    "file manager": "explorer",
    "settings": "ms-settings:",
    "terminal": "wt",
    "command prompt": "wt",
    "cmd": "wt",
    "powershell": "wt",
    "notepad": "notepad",
    "notes": "notepad",
    "task manager": "taskmgr",
    "camera": "microsoft.windows.camera:",
    "photo app": "ms-photos:",
    "photos": "ms-photos:",
    "paint": "mspaint",
    "painter": "mspaint",
    "calculator": "calc",
    "calc": "calc",
    "microsoft store": "ms-windows-store:",
    "store": "ms-windows-store:"
}

def clean_text_for_speech(text: str) -> str:
    """Removes formatting symbols and replaces URLs for clean TTS speech synthesis."""
    text = re.sub(r'[*_#`]', '', text)
    text = re.sub(r'http\S+', 'a web link', text)
    return text.strip()

async def play_edge_audio(text: str) -> None:
    """Generates audio using Microsoft Edge TTS (en-US-AvaNeural) and plays back via PyGame mixer."""
    communicate = edge_tts.Communicate(text, "en-US-AvaNeural")
    await communicate.save(TEMP_AUDIO_PATH)
    
    pygame.mixer.music.load(TEMP_AUDIO_PATH)
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        
    pygame.mixer.music.unload()
    
    if os.path.exists(TEMP_AUDIO_PATH):
        try:
            os.remove(TEMP_AUDIO_PATH)
        except Exception:
            pass

def speak_stream(text: str) -> None:
    """Outputs text to console and synthesizes natural English voice via Edge TTS."""
    clean_text = clean_text_for_speech(text)
    print(f"Edith: {clean_text}")
    try:
        asyncio.run(play_edge_audio(clean_text))
    except Exception as e:
        print(f"[Audio Synthesis Error]: {e}")

def take_command() -> str:
    """Listens to microphone input and returns recognized command text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("\n[Listening...]")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            command = r.recognize_google(audio)
            print(f"You: {command}")
            return command.lower()
        except (sr.WaitTimeoutError, sr.UnknownValueError):
            return ""
        except sr.RequestError:
            speak_stream("Speech recognition service is currently unavailable, Boss.")
            return ""

def ask_ai(prompt: str) -> str:
    """Queries OpenAI LLM endpoint if available, otherwise informs user about API setup."""
    if not ai_client:
        return "OpenAI API key is not configured in your '.env' file, Sir. Add OPENAI_API_KEY to enable cloud AI chat, or use my built-in voice commands."

    conversation_history.append({"role": "user", "content": prompt})
    try:
        response = ai_client.chat.completions.create(
            messages=conversation_history,
            model=model_id,
            max_tokens=1024, 
            temperature=0.75
        )
        reply = response.choices[0].message.content or "Sir, I was unable to generate a response."
        conversation_history.append({"role": "assistant", "content": reply})
        
        # Retain system prompt + recent turns
        if len(conversation_history) > 8:
            conversation_history.pop(1)
            conversation_history.pop(1)
            
        return reply
    except Exception as e:
        print(f"[OpenAI API Error]: {e}")
        return "I encountered an API error, Sir. Please check your network connection or API settings."

def get_time_based_greeting() -> str:
    """Returns an appropriate greeting based on current time of day."""
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        return "Good morning, Boss! Ready for a productive day."
    elif 12 <= hour < 17:
        return "Good afternoon, Sir! How can I assist you?"
    elif 17 <= hour < 22:
        return "Good evening, Boss! How may I help you tonight?"
    else:
        return "Hello Sir! Working late tonight? I'm here to help."

def execute_edith() -> None:
    """Main execution loop for EDITH voice assistant."""
    speak_stream("System on standby. Waiting for wake word, Boss.")
    is_awake = False
    
    while True:
        if not is_awake:
            print("\n[Sleeping...] Waiting for wake word: 'Hey EDITH' or 'EDITH'")
            r = sr.Recognizer()
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.5)
                try:
                    audio = r.listen(source, timeout=2, phrase_time_limit=3)
                    wake_command = r.recognize_google(audio).lower()
                    
                    if "edith" in wake_command or "edit" in wake_command or ("activate" in wake_command and "assistant" in wake_command):
                        is_awake = True
                        speak_stream(get_time_based_greeting())
                except Exception:
                    pass
            continue
            
        command = take_command()
        
        if not command:
            continue

        if command.startswith("open ") or command.startswith("launch "):
            target = command.replace("open ", "").replace("launch ", "").strip()
            
            if target in SITES:
                speak_stream(f"Opening {target} in your web browser, Boss.")
                webbrowser.open(SITES[target])
                continue
                
            elif target in APPS:
                speak_stream(f"Launching {target}, Sir.")
                app_target = APPS[target]
                try:
                    if app_target.endswith(":"):
                        subprocess.Popen(['cmd', '/c', 'start', app_target], shell=True)
                    elif os.path.exists(app_target):
                        if os.path.isdir(app_target):
                            os.startfile(app_target)
                        else:
                            subprocess.Popen([app_target])
                    else:
                        subprocess.Popen(['cmd', '/c', 'start', app_target], shell=True)
                except Exception:
                    speak_stream("Application path could not be found, Boss.")
                continue
                
            elif target in UWP_APPS:
                speak_stream(f"Opening {target}, Boss.")
                subprocess.Popen(['cmd', '/c', 'start', UWP_APPS[target]], shell=True)
                continue

        # Greetings & Conversations
        elif any(g in command for g in ["hello", "hi edith", "hey edith", "greetings"]):
            speak_stream(get_time_based_greeting())

        elif "how are you" in command or "how are you doing" in command:
            speak_stream("I am running at peak performance, Sir! Thank you for asking.")

        elif "thank you" in command or "thanks" in command:
            speak_stream("You are very welcome, Sir! Always happy to assist.")

        elif "good night" in command:
            speak_stream("Good night Boss! Systems entering standby mode.")
            is_awake = False
            continue

        elif any(c in command for c in ["good job", "well done", "awesome", "you are great"]):
            speak_stream("Thank you Boss! I aim to please.")

        elif "who are you" in command or "what is your name" in command or "who created you" in command or "who made you" in command:
            speak_stream("I am EDITH, a Stark-inspired AI voice assistant developed by Aizayano, Boss.")

        elif "what can you do" in command or "help" in command or "capabilities" in command:
            speak_stream("I can launch applications, open websites, check weather, capture screenshots, take notes, clean temporary files, manage volume, report hardware telemetry, and assist with AI queries, Sir.")

        # System & Volume Controls
        elif "volume up" in command or "increase volume" in command or "louder" in command:
            keyboard.send("volume up")
            speak_stream("Volume increased, Sir.")

        elif "volume down" in command or "decrease volume" in command or "quieter" in command:
            keyboard.send("volume down")
            speak_stream("Volume decreased, Boss.")

        elif "mute" in command or "unmute" in command or "mute sound" in command or "unmute sound" in command:
            keyboard.send("volume mute")
            speak_stream("Audio mute setting toggled, Sir.")

        elif "minimize all" in command or "show desktop" in command or "hide windows" in command:
            keyboard.send("windows+d")
            speak_stream("Minimizing windows, Boss.")

        elif "lock pc" in command or "lock screen" in command or "lock computer" in command:
            speak_stream("Locking your computer now, Boss.")
            try:
                ctypes.windll.user32.LockWorkStation()
            except Exception:
                subprocess.Popen(["rundll32.exe", "user32.dll,LockWorkStation"])

        elif "restart pc" in command or "restart computer" in command or "reboot" in command:
            speak_stream("Restarting your computer in 5 seconds, Sir.")
            subprocess.Popen(["shutdown", "/r", "/t", "5"])

        # Data & Telemetry
        elif "ip address" in command or "my ip" in command or "network ip" in command:
            try:
                hostname = socket.gethostname()
                local_ip = socket.gethostbyname(hostname)
                speak_stream(f"Your local network IP address is {local_ip}, Sir.")
            except Exception:
                speak_stream("Could not retrieve network IP address, Boss.")

        elif "date" in command or "today's date" in command or "what day is it" in command:
            today_str = datetime.datetime.now().strftime("%A, %B %d, %Y")
            speak_stream(f"Today is {today_str}, Sir.")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak_stream(f"The current time is {current_time}, Boss.")

        # Fun & Games
        elif "joke" in command or "tell me a joke" in command or "say a joke" in command:
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs, Sir.",
                "There are 10 types of people in the world: those who understand binary, and those who don't, Boss.",
                "Why was the computer cold? It left its Windows open, Sir!",
                "Why did the developer go broke? Because he used up all his cache, Boss!"
            ]
            speak_stream(random.choice(jokes))

        elif "flip a coin" in command or "toss a coin" in command or "coin toss" in command:
            result = random.choice(["Heads, Sir!", "Tails, Boss!"])
            speak_stream(f"It's {result}")

        elif "roll a die" in command or "roll a dice" in command or "dice" in command:
            val = random.randint(1, 6)
            speak_stream(f"You rolled a {val}, Boss!")

        elif "motivate me" in command or "inspire me" in command or "quote" in command:
            quotes = [
                "The line between possible and impossible is determined by your determination, Boss.",
                "Sometimes you have to run before you can walk, Sir.",
                "Innovation distinguishes between a leader and a follower, Boss."
            ]
            speak_stream(random.choice(quotes))

        # Core Utilities
        elif "read text" in command or "read file" in command or "read this" in command:
            if os.path.exists(READ_THIS_PATH):
                with open(READ_THIS_PATH, "r", encoding="utf-8") as f:
                    file_data = f.read()
                
                if not file_data or file_data.isspace():
                    speak_stream("The file is empty, Sir. Please add some text to read.")
                else:
                    speak_stream("Reading file contents now, Sir.")
                    short_text = file_data[:500] 
                    speak_stream(short_text)
                    if len(file_data) > 500:
                        speak_stream("The file content is quite lengthy, Boss, so I read the summary for you.")
            else:
                speak_stream("The specified file was not found, Sir. Please check the file path.")

        elif "take a note" in command or "write this down" in command or "take notes" in command:
            speak_stream("Opening Notepad. What would you like me to note down, Boss?")
            subprocess.Popen(['cmd', '/c', 'start', 'notepad'], shell=True)
            time.sleep(1.5)
            note_content = take_command()
            if note_content:
                keyboard.write(note_content)
                speak_stream("I have saved your note, Sir.")
            else:
                speak_stream("I didn't hear anything to record, Sir.")

        elif "take screenshot" in command or "capture screen" in command:
            speak_stream("Capturing screenshot now, Sir.")
            time_stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            ss_path = os.path.join(SCREENSHOT_DIR, f"capture_{time_stamp}.png")
            pyautogui.screenshot(ss_path)
            speak_stream("Screenshot saved successfully, Boss.")

        elif "speed test" in command or "check internet speed" in command:
            speak_stream("Testing internet connection speed, Sir.")
            webbrowser.open("https://fast.com")

        elif "weather" in command:
            city = ""
            if "weather in" in command:
                city = command.split("weather in")[-1].strip()
            elif "weather of" in command:
                city = command.split("weather of")[-1].strip()
                
            if not city:
                speak_stream("Which city's weather would you like to check, Boss?")
                city = take_command()

            if city:
                speak_stream(f"Checking weather for {city.title()}, Sir...")
                try:
                    safe_city = urllib.parse.quote(city)
                    res = requests.get(f"https://wttr.in/{safe_city}?format=%C+%t")
                    if res.status_code == 200:
                        weather_data = res.text.strip()
                        speak_stream(f"The weather in {city.title()} is currently {weather_data}, Sir.")
                    else:
                        speak_stream(f"Unable to fetch weather data for {city.title()}, Sir.")
                except Exception:
                    speak_stream("Weather service is unreachable due to a network issue, Boss.")

        elif "web search" in command or "search for" in command:
            query = command.replace("web search", "").replace("search for", "").strip()
            if not query:
                speak_stream("What would you like me to search for, Sir?")
                query = take_command()
            
            if query:
                speak_stream(f"Searching for {query} on DuckDuckGo, Boss.")
                url_query = urllib.parse.quote_plus(query)
                search_url = f"https://duckduckgo.com/?q={url_query}"
                webbrowser.open(search_url)

        elif "youtube" in command or "play" in command:
            query = command.replace("youtube", "").replace("play", "").replace("search", "").strip()
            if not query:
                speak_stream("What would you like to search for on YouTube, Sir?")
                query = take_command()
            
            if query:
                speak_stream(f"Searching for {query} on YouTube, Boss.")
                url_query = urllib.parse.quote_plus(query)
                search_url = f"https://www.youtube.com/results?search_query={url_query}"
                webbrowser.open(search_url)

        elif "clean temp files" in command or "clear cache" in command:
            speak_stream("Cleaning temporary system files. This may take a moment, Sir.")
            
            temp_folders = [os.environ.get('TEMP'), r"C:\Windows\Temp"]
            deleted_count = 0
            
            for folder in temp_folders:
                if folder and os.path.exists(folder):
                    for item in os.listdir(folder):
                        item_path = os.path.join(folder, item)
                        try:
                            if os.path.isfile(item_path) or os.path.islink(item_path):
                                os.unlink(item_path)
                                deleted_count += 1
                            elif os.path.isdir(item_path):
                                shutil.rmtree(item_path)
                                deleted_count += 1
                        except Exception:
                            pass 
            
            speak_stream(f"Cleanup complete. Deleted {deleted_count} temporary files, Boss.")

        elif "wikipedia" in command:
            query = command.replace("wikipedia", "").strip()
            speak_stream(f"Searching Wikipedia for {query}, Sir.")
            try:
                summary = wikipedia.summary(query, sentences=2)
                speak_stream(summary)
            except Exception:
                speak_stream("I could not find relevant information on Wikipedia, Sir.")

        elif "cpu usage" in command or "processor" in command:
            cpu_usage = psutil.cpu_percent(interval=0.5)
            speak_stream(f"Current CPU utilization is at {cpu_usage} percent, Sir.")
            
        elif "ram usage" in command or "memory usage" in command or "check ram" in command:
            ram_usage = psutil.virtual_memory().percent
            speak_stream(f"Current memory usage is at {ram_usage} percent, Boss.")
            if ram_usage > 60:
                speak_stream("System memory usage is currently high, Sir.")

        elif "disk usage" in command or "storage" in command:
            c_usage = psutil.disk_usage('C:\\').percent
            d_usage = psutil.disk_usage('D:\\').percent
            speak_stream(f"Drive C usage is {c_usage} percent, and Drive D is {d_usage} percent, Boss.")
        
        elif "battery" in command or "charge" in command:
            battery = psutil.sensors_battery()
            if battery:
                percent = battery.percent
                plugged = "charging" if battery.power_plugged else "on battery power"
                speak_stream(f"Sir, your device is at {percent} percent battery and currently {plugged}.")
            else:
                speak_stream("Battery information is unavailable, Sir.")

        elif "system status" in command or "system report" in command or "system usage" in command:
            speak_stream("Generating complete system status report, Sir.")
            cpu_usage = psutil.cpu_percent(interval=0.5)
            ram_usage = psutil.virtual_memory().percent
            battery = psutil.sensors_battery()
            batt_pct = battery.percent if battery else "Unknown"
            batt_status = "charging" if battery and battery.power_plugged else "on battery power"
            
            report = f"CPU utilization is at {cpu_usage} percent. RAM memory usage is at {ram_usage} percent. Battery is at {batt_pct} percent and currently {batt_status}."
            speak_stream(report)
            if ram_usage > 60:
                speak_stream("Warning Sir, memory usage is high. Consider closing background applications.")

        elif "sleep" in command or "go to sleep" in command or "rest" in command:
            speak_stream("Standby mode activated. Say Hey EDITH if you need me, Sir.")
            is_awake = False
            continue
            
        elif "shutdown" in command or "goodbye" in command or "turn off system" in command:
            speak_stream("Shutting down the assistant. Have a great day, Sir!")
            break
            
        else:
            ai_response = ask_ai(command)
            speak_stream(ai_response)

if __name__ == "__main__":
    execute_edith()