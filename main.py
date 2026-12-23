
import speech_recognition as sr
import win32com.client
import webbrowser
import os
import urllib.parse
import ctypes
import datetime


# Initialize Tony's voice
speaker = win32com.client.Dispatch("SAPI.SpVoice")


def say(text):
    speaker.Speak(str(text))


# Control music using keyboard media keys
def press_media_key(key):
    ctypes.windll.user32.keybd_event(key, 0, 0, 0)
    ctypes.windll.user32.keybd_event(key, 0, 2, 0)


# Listen and recognize voice
def takeCommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

        try:
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query.lower()

        except Exception:
            print("Could not recognize voice.")
            return ""


# Websites Tony can open
sites = [
    ["youtube", "https://www.youtube.com"],
    ["wikipedia", "https://www.wikipedia.org"],
    ["google", "https://www.google.com"]
]


# Main program
if __name__ == "__main__":

    print("Tony is starting...")
    say("Tony is here to serve Boss")

    while True:

        query = takeCommand()

        if not query:
            say("Sorry, I didn't catch that. Can you repeat?")
            continue

        # Exit Tony
        elif "goodbye tony" in query:
            say("Goodbye Boss!")
            break

        # Open Spotify
        elif "open spotify" in query:
            say("Opening Spotify")
            try:
                os.startfile("spotify:")
            except Exception as e:
                print("Spotify Error:", e)
                say("Sorry, I couldn't open Spotify")

        # Pause music
        elif "pause music" in query:
            say("Pausing music")
            press_media_key(0xB3)

        # Resume music
        elif "resume music" in query or "play music" in query:
            say("Resuming music")
            press_media_key(0xB3)

        # Search and play a song on Spotify
        elif query.startswith("play "):
            song = query.replace("play ", "", 1).strip()

            if song:
                say(f"Playing {song} on Spotify")
                search_query = urllib.parse.quote(song)
                os.startfile(
                    f"spotify:search:{search_query}"
                )
            else:
                say("Please tell me the song name")

        # Open websites
        elif query.startswith("open "):
            handled = False

            for site in sites:
                if query == f"open {site[0]}":
                    say(f"Opening {site[0]} Boss")
                    webbrowser.open(site[1])
                    handled = True
                    break

            if not handled:
                say("Sorry, I don't know that website yet.")

        # Tell the time
        elif "the time" in query or "what time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            say(f"Boss, it is {current_time}")

        # Unknown command
        else:
            say("Sorry Boss, I don't know how to do that yet.")
