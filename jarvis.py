import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import pyjokes
import os
import psutil
from selenium import webdriver

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't understand")
        return ""

# Start Jarvis
speak("Hello Avinash, I am your advanced Jarvis")

# Track opened apps and websites
driver = None
opened_apps = {}

while True:
    command = listen()

    # ------------------ TIME ------------------
    if "time" in command:
        time_str = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time_str)

    # ------------------ GOOGLE ------------------
    elif "google" in command:
        speak("Opening Google")
        driver = webdriver.Chrome()  # requires chromedriver.exe
        driver.get("https://www.google.com")

    elif "close google" in command:
        if driver:
            speak("Closing Google")
            driver.quit()
            driver = None
        else:
            speak("Google is not open")

    # ------------------ YOUTUBE ------------------
    elif "youtube" in command:
        speak("Opening YouTube")
        driver = webdriver.Chrome()  # requires chromedriver.exe
        driver.get("https://www.youtube.com")

    elif "close youtube" in command:
        if driver:
            speak("Closing YouTube")
            driver.quit()
            driver = None
        else:
            speak("YouTube is not open")

    # ------------------ WIKIPEDIA ------------------
    elif "wikipedia" in command:
        speak("Searching Wikipedia...")
        topic = command.lower().replace("wikipedia", "").strip()
        if topic == "":
            speak("Please tell me what to search on Wikipedia")
        else:
            try:
                result = wikipedia.summary(topic, sentences=2, auto_suggest=False)
                speak("According to Wikipedia")
                speak(result)
            except:
                speak("Sorry, I could not find it on Wikipedia")

    # ------------------ JOKE ------------------
    elif "joke" in command:
        joke = pyjokes.get_joke()
        speak(joke)

    # ------------------ CALCULATOR ------------------
    elif "calculator" in command:
        speak("Opening Calculator")
        os.system("start calc")
        opened_apps["calc.exe"] = True

    elif "close calculator" in command:
        for proc in psutil.process_iter():
            if proc.name().lower() == "calc.exe":
                proc.kill()
                speak("Closed Calculator")
                opened_apps.pop("calc.exe", None)

    # ------------------ VS CODE ------------------
    elif "vs code" in command or "vscode" in command:
        speak("Opening VS Code")
        os.system("start code")  # make sure 'code' is in PATH
        opened_apps["Code.exe"] = True

    elif "close vs code" in command or "close vscode" in command:
        for proc in psutil.process_iter():
            if proc.name().lower() == "code.exe":
                proc.kill()
                speak("Closed VS Code")
                opened_apps.pop("Code.exe", None)

    # ------------------ EXIT ------------------
    elif "exit" in command or "stop" in command:
        speak("Goodbye Avinash")
        if driver:
            driver.quit()
        for app in list(opened_apps.keys()):
            for proc in psutil.process_iter():
                if proc.name().lower() == app.lower():
                    proc.kill()
        break
