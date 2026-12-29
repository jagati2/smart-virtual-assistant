import datetime
import os
import smtplib
import webbrowser
from email.message import EmailMessage
from pathlib import Path

import pyttsx3
import speech_recognition as sr
import wikipedia
from dotenv import load_dotenv

# Personal settings live in a .env file next to this script, which Git ignores
load_dotenv(Path(__file__).resolve().parent / ".env")

WEBSITES = {
    "open youtube": "https://www.youtube.com",
    "open google": "https://www.google.com",
    "open stackoverflow": "https://stackoverflow.com",
    "open stack overflow": "https://stackoverflow.com",
}

engine = pyttsx3.init()


def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()


def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am Steve")


def take_command():
    """Listen to the microphone and return what was said in lower case."""
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 1
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
    except sr.UnknownValueError:
        speak("I did not get you. Could you please repeat that?")
        return ""
    except sr.RequestError:
        speak("I could not reach the speech service")
        return ""
    print(f"User said: {query}")
    return query.lower()


def send_email(content):
    sender = os.environ["EMAIL_ADDRESS"]
    message = EmailMessage()
    message["From"] = sender
    message["To"] = os.environ["EMAIL_TO"]
    message["Subject"] = "Message from Steve"
    message.set_content(content)

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, os.environ["EMAIL_APP_PASSWORD"])
        server.send_message(message)


def search_wikipedia(query):
    topic = query.replace("wikipedia", "").strip()
    speak("Searching Wikipedia")
    try:
        speak("According to Wikipedia, " + wikipedia.summary(topic, sentences=2))
    except wikipedia.exceptions.WikipediaException:
        speak("I could not find one clear answer for that")


def play_music():
    folder = os.environ.get("MUSIC_DIR", "")
    songs = sorted(Path(folder).glob("*.mp3")) if folder else []
    if songs:
        os.startfile(songs[0])
    else:
        speak("I could not find any songs")


def email_by_voice():
    speak("What should I say?")
    content = take_command()
    if not content:
        return
    speak(f"You said: {content}. Should I send it?")
    if "yes" not in take_command().split():
        speak("I did not send it")
        return
    try:
        send_email(content)
        speak("Email has been sent")
    except (KeyError, OSError, smtplib.SMTPException) as error:
        print(repr(error))
        speak("I was not able to send the email")


def handle(query):
    """Run one command. Return False when it is time to stop."""
    if query in ("stop", "exit", "quit", "goodbye"):
        speak("Goodbye")
        return False
    if "wikipedia" in query:
        search_wikipedia(query)
    elif "play music" in query:
        play_music()
    elif "the time" in query:
        speak(datetime.datetime.now().strftime("The time is %H:%M"))
    elif "send email" in query or "send an email" in query:
        email_by_voice()
    else:
        for phrase, url in WEBSITES.items():
            if phrase in query:
                webbrowser.open(url)
                break
    return True


if __name__ == "__main__":
    wish_me()
    while handle(take_command()):
        pass
