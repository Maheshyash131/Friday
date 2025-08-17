import speech_recognition as sr
import pyttsx3
from datetime import datetime
import webbrowser
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=API_KEY)

# Speech recognizer
r = sr.Recognizer()
name = "Mahesh"
current_time = datetime.now().strftime("%H:%M")

if current_time < "12:00":
    current = "Good Morning "
elif current_time < "17:00":
    current = "Good Afternoon "
else:
    current = "Good Evening "

def speak(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    for v in voices:
        if "zira" in v.name.lower():
            engine.setProperty('voice', v.id)
            break
    engine.say(text)
    engine.runAndWait()
    print("Friday:", text)

def dotask(task):
    if task.lower().startswith("open"):
        w = task[5:].lower()
        print(w)
        webbrowser.open(f"https://www.{w}.com")
        speak(f"Opening {w}")

    elif task.lower().startswith("play"):
        song = task[5:].lower()
        s = song.replace(" ", "+")
        webbrowser.open(f"https://www.youtube.com/results?search_query={s}")
        speak(f"Showing results of {song} in YouTube")

    else:
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are Friday, a smart voice assistant."},
                    {"role": "user", "content": task}
                ]
            )
            reply = response.choices[0].message.content
            speak(reply)
        except Exception as e:
            speak("Sorry boss, I couldn't connect to OpenAI.")
            print("OpenAI Error:", e)

if __name__ == "__main__":
    speak(f"{current}{name}, I am your personal assistant Friday!")

    while True:
        print("Starting...")
        try:
            with sr.Microphone() as source:
                print("Call 'Friday' to activate")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
                command = r.recognize_google(audio)
            if command.lower() == "friday":
                speak("Yes boss!")
                with sr.Microphone() as source:
                    print("Listening for command...")
                    audio = r.listen(source, timeout=2, phrase_time_limit=2)
                    task = r.recognize_google(audio)
                    task = task.lower()
                    print("Command received:", task)
                    dotask(task)

        except Exception as e:
            print("Repeat it again", e)
