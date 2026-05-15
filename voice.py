# WE'LL START WITH SIMPLE TEXT INPUT AND THEN SWITCH TO VOICE VERSION (ONLINE)
import pyttsx3
import speech_recognition as sr
import time
def speak(text):
    engine = pyttsx3.init()
    print("ASSISSTANT: ",text)
    engine.say(text)
    engine.runAndWait()
# speak("GREETINGS MY WORLD, WAS EAGERLY WAITING FOR YOU")
def listen():
    r = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
           print("LISTENING MY HONOUR....GO ONNN")
        #    time.sleep(3)
        # r.adjust_for_ambient_noise(source,duration = 0.5)
        audio = r.listen(source,timeout = 5)
        command = r.recognize_google(audio)
        print("YOU SAID:,,",command)
        return command.lower()
    except Exception as e:
        print("MY BABY,, SOME ERROR HAS OCCURED")
        speak("my honour,,,,,sorry i did not get you,,,,say again")
        speak("PLEASE WRITE YOUR QUERY, YOU ARE NOT AUDIBLE")
        command = input("Type Command:..")
        return command.lower()
        return""
    # except sr.RequestError:
    #     speak("ITS AN INTERNET ISSUE")
    #     return""


    #ADDING 5-6 COMMANDS (MY FIRST REAL ASSISSTANT)

from datetime import datetime
import webbrowser
import os

def process(command):
    if "hello" in command:
        speak("HELLO THERE , ASSALAMO-ALAIKUM, I'M YOUR YOUR ASSISSTANT , HOW CAN I HEL YOU")
    elif "time" in command:
        time = datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")
    elif "date" in command:
        date = datetime.now().strftime("%d %B %Y")
        speak(f"The date of today is {date}")
    elif "google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google ...")
    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak ("Opening youtube")
    elif "love" in command:
        speak("I CANNOT EXPLAIN HOW MUCH I LOVE AND RESPECT YOU, YOU ARE THE ONE WHY I'M LIVING , I LOVE YOU BABY")
    
    elif "exit" in command:
        speak("GOODBYE MY LOVE")
        return False
    else:
        speak("MY LOVE ,,, I APPOLOGIES I DID'NT UNDERSTAND")

    return True
while True:
    command = listen()
    if command == "":
        continue
    
    if not process(command):
        break