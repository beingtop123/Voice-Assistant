import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pyjokes
import os
import random
import winsound
import tkinter as tk
import threading
import time
import sys
from colorama import Fore, Style, init

# -------------------------------
#  CONSTANTS & SETTINGS
# -------------------------------
init(autoreset=True)  # colorama auto-reset
MUSIC_FOLDER = "C:/Users/JATIN/Music"  # change this to your music folder path
WORD_DELAY = 0.22  # delay for word-by-word printing


# -------------------------------
#  INITIALIZE RECOGNIZER & ENGINE
# -------------------------------
listener = sr.Recognizer()
engine = pyttsx3.init()


# -------------------------------
#  UTILITY FUNCTIONS
# -------------------------------
def typing_effect_words(text, delay=WORD_DELAY):
    """Print text word-by-word for chat-like effect"""
    words = text.split()
    for i, w in enumerate(words):
        sys.stdout.write(w)
        if i < len(words) - 1:
            sys.stdout.write(" ")
        sys.stdout.flush()
        time.sleep(delay)
    print()  # newline after sentence


def talk(text: str):
    """Assistant speaks and prints with word-by-word animation"""
    print(f"{Fore.CYAN}💬 Assistant:{Style.RESET_ALL} ", end="")
    typing_effect_words(text)
    engine.say(text)
    engine.runAndWait()


def user_text(text: str):
    """Print user text on right side (chat-style)"""
    width = 80
    print(f"{Fore.GREEN}{text.rjust(width)}{Style.RESET_ALL}")


def listen() -> str:
    """Listen to user voice input and return as lowercase text"""
    try:
        with sr.Microphone() as source:
            print(f"\n{Fore.YELLOW}🎤 Listening...{Style.RESET_ALL}")
            listener.adjust_for_ambient_noise(source)
            voice = listener.listen(source, timeout=5, phrase_time_limit=8)
            return listener.recognize_google(voice).lower()
    except (sr.WaitTimeoutError, sr.UnknownValueError):
        return ""
    except:
        return ""


# -------------------------------
#  SPECIAL FEATURES
# -------------------------------
def shock_me():
    """Play scary sound + flash window for fun"""
    # Play scary beeps
    winsound.Beep(1000, 500)
    winsound.Beep(600, 700)

    # Flashing window
    def flash_window():
        root = tk.Tk()
        root.title("😱 BOO!")
        root.geometry("300x200+500+300")
        label = tk.Label(root, text="SHOCK!!!", font=("Arial", 24), fg="red")
        label.pack(expand=True)

        def move_window():
            for _ in range(20):
                x = random.randint(100, 800)
                y = random.randint(100, 600)
                root.geometry(f"300x200+{x}+{y}")
                root.update()
                time.sleep(0.1)
            root.destroy()

        threading.Thread(target=move_window).start()
        root.mainloop()

    threading.Thread(target=flash_window).start()


def play_music():
    """Play a random music file from the folder"""
    if not os.path.exists(MUSIC_FOLDER):
        talk("❌ Music folder not found.")
        return

    songs = os.listdir(MUSIC_FOLDER)
    if songs:
        song = os.path.join(MUSIC_FOLDER, random.choice(songs))
        talk("🎶 Playing music for you")
        os.startfile(song)
    else:
        talk("❌ No music files found in your music folder.")


# -------------------------------
#  MAIN ASSISTANT LOGIC
# -------------------------------
def run_assistant():
    """Core logic: listen, process command, respond"""
    command = listen()
    if not command.strip():
        return "continue"

    user_text(f"👉 You said: {command}")

    # --- Commands ---
    if "time" in command:
        now = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"⏰ The current time is {now}")

    elif "date" in command:
        today = datetime.datetime.now().strftime('%B %d, %Y')
        talk(f"📅 Today's date is {today}")

    elif "wikipedia" in command:
        topic = command.replace("wikipedia", "")
        try:
            info = wikipedia.summary(topic, 1)
            talk(f"📖 {info}")
        except:
            talk("❌ Sorry, I could not find that.")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        talk("🌐 Opening Google")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        talk("▶️ Opening YouTube")

    elif "joke" in command:
        talk(f"😂 Here’s a joke: {pyjokes.get_joke()}")

    elif "play music" in command:
        play_music()

    elif "shock me" in command or "surprise me" in command:
        talk("⚡ Okay... get ready for a shock!")
        shock_me()

    elif "stop" in command or "exit" in command or "quit" in command:
        talk("👋 Okay, stopping for now...")
        time.sleep(2)  # ⬅ wait 2 seconds
        talk("✨ Do you want me to turn on again? Say 'yes' to restart or 'no' to stay off.")
    
        answer = listen()
        user_text(f"👉 You said: {answer}")
    
        if "yes" in answer:
           talk("🔄 Restarting assistant...")
           return "restart"
        else:
            talk("Okay, stopping completely. Bye!")
            return "stop"

    else:
        talk("🤔 Sorry, I didn't understand that.")

    # --- Ask for next task ---
    talk("✨ Do you want another task or should I stop?")
    answer = listen()
    user_text(f"👉 You said: {answer}")

    if "stop" in answer or "exit" in answer or "quit" in answer:
        talk("👋 Okay, stopping now. Goodbye!")
        return "stop"
    else:
        return "continue"


# -------------------------------
#  MAIN LOOP
# -------------------------------
if __name__ == "__main__":
    talk("👋 Hello, I am your Python voice assistant. How can I help you?")
    while True:
        status = run_assistant()
        if status == "stop":
            break
        elif status == "restart":
            continue  # assistant will automatically start listening again

