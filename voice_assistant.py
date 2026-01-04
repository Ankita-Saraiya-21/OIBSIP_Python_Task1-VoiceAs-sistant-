import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except:
            print("Mic Timeout! No speech detected.")
            return "none"

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I did not understand.")
        return "none"
    except sr.RequestError:
        print("Internet error!")
        return "none"

while True:
    command = take_command()

    if command == "none":
        continue

    # --- Hello ---
    if "hello" in command:
        speak("Hello! How can I help you?")

    # --- Time ---
    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The current time is " + time)

    # --- Date ---
    elif "date" in command or "current date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + date)

    # --- Web Search ---
    elif "search" in command:
        speak("What should I search?")
        query = take_command()
        if query != "none":
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak("Searching for " + query)

    # --- Exit ---
    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        break

    else:
        speak("Sorry, I did not understand that command.")
