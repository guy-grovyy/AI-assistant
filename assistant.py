# ================== IMPORTS ==================

# Built-in
import os
import sys
import time
import datetime
import random

# External
import pyttsx3
import speech_recognition as sr
import webbrowser as wb
import pywhatkit as wk
import pyautogui as pi
import pyjokes
import randfacts

# Local
from news import *
from weather import *



# ================== HELPER FUNCTIONS ==================

def speak(audio):
    engine = pyttsx3.init()   # fresh engine every time
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 180)
    engine.say(audio)
    engine.runAndWait()
def say(text):
    print(text)
    speak(text)

def wishMe():
    hour = int(datetime.datetime.now().hour)

    if hour >= 0 and hour < 12:
        say("Good Morning Sir")
    elif hour >= 12 and hour < 18:
        say("Good Afternoon Sir")
    else:
        say("Good Evening Sir")

    say("Ready To Comply")

def takeCommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query

    except Exception:
        print("Say that again please...")
        return None

# ================== MAIN PROGRAM ==================

if __name__ == "__main__":
    wishMe()

    while True:
        time.sleep(0.5)   
        query = takeCommand()

        if query is None:
            continue

        query = query.lower()

        # ================== BASIC CONVERSATION ==================

        if 'friday' in query:
            say("Hi Sir")

        elif 'how' in query:
            say("I am fine Sir, what about you")

        elif 'also fine' in query:
            say("Glad to know sir, how may I assist you today")

        elif 'introduce yourself' in query:
            say("My name is Friday, I am a personal AI voice assistant created by Ayush Grover")

        elif 'who' in query or 'hu' in query:
            say("I am Friday, your personal voice assistant")

        # ================== WEB AUTOMATION ==================

        elif 'open google' in query:
            say("What should I search?")
            qry = takeCommand()
            if qry:
                wb.open(f"https://www.google.com/search?q={qry}")
                say(f"Searching for {qry}")

        elif 'open youtube' in query:
            say("What would you like to watch?")
            qry = takeCommand()
            if qry:
                wk.playonyt(qry)

        # ================== KEYBOARD AUTOMATION ==================

        elif 'new tab' in query:
            pi.hotkey('ctrl', 't')

        elif 'close this tab' in query:
            pi.hotkey('ctrl', 'w')

        elif 'next tab' in query:
            pi.hotkey('ctrl', 'tab')

        elif 'previous tab' in query:
            pi.hotkey('ctrl', 'shift', 'tab')

        elif 'scroll down' in query:
            pi.scroll(1000)

        elif 'scroll up' in query:
            pi.scroll(-1000)

        elif 'type' in query:
            text = query.replace("type", "")
            pi.write(text)
            pi.press("enter")

        elif 'next line' in query:
            pi.press('enter')

        # ================== SYSTEM CONTROL ==================

        elif 'open notepad' in query:
            os.system("start notepad")

        elif 'open command prompt' in query:
            os.system("start cmd")

        elif 'open chrome' in query:
            pi.press('win')
            time.sleep(1)
            pi.write('chrome')
            pi.press('enter')

        elif 'close notepad' in query:
            os.system("taskkill /f /im notepad.exe")

        elif 'close command prompt' in query:
            os.system("taskkill /f /im cmd.exe")

        elif 'close chrome' in query:
            os.system("taskkill /f /im chrome.exe")

        # ================== UTILITIES ==================

        elif 'what is the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            say(f"The time is {strTime}")

        elif 'take screenshot' in query:
            say("Tell me a name for the file")
            name = takeCommand()
            if name:
                time.sleep(2)
                img = pi.screenshot()
                img.save(f"{name}.png")
                say("Screenshot saved")

        # ================== CALCULATOR ==================

        elif 'calculate' in query:
            say("Please say operation like add 5 and 3")

            r = sr.Recognizer()
            with sr.Microphone() as source:
                audio = r.listen(source)

            try:
                command = r.recognize_google(audio)
                parts = command.split()

                if 'add' in parts:
                    nums = [float(i) for i in parts if i.isdigit()]
                    say(f"Result is {sum(nums)}")

                elif 'subtract' in parts:
                    nums = [float(i) for i in parts if i.isdigit()]
                    say(f"Result is {nums[0] - nums[1]}")

                elif 'multiply' in parts:
                    nums = [float(i) for i in parts if i.isdigit()]
                    say(f"Result is {nums[0] * nums[1]}")

                elif 'divide' in parts:
                    nums = [float(i) for i in parts if i.isdigit()]
                    if nums[1] != 0:
                        say(f"Result is {nums[0] / nums[1]}")
                    else:
                        say("Cannot divide by zero")

            except:
                say("Sorry, I could not understand")

        # ================== FUN ==================

        elif 'tell me a joke' in query:
            say(pyjokes.get_joke())

        elif 'tell me a fact' in query:
            say(randfacts.get_fact())

        # ================== NEWS ==================

        elif 'news' in query:
            for article in articles:
                say(article)

        # ================== WEATHER ==================

        elif 'weather' in query:
            temperature = temp()
            description = desc()

            if temperature and description:
                say(f"Temperature is {temperature} degree Celsius with {description}")
            else:
                say("Unable to fetch weather")

        # ================== EXIT ==================

        elif 'exit' in query or 'quit' in query:
            say("Goodbye Sir")
            break

        # ================== DEFAULT ==================

        else:
            say("Please say a valid command")