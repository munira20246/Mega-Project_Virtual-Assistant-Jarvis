import speech_recognition as sr
import pyttsx3
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    c = c.lower()
    print(f"Processing command: {c}")

    if "open google" in c or "google" in c:
        speak("Opening Google")
        os.system("start https://google.com")

    elif "open youtube" in c or "youtube" in c:
        speak("Opening YouTube")
        os.system("start https://youtube.com")

    elif "open facebook" in c or "facebook" in c:
        speak("Opening Facebook")
        os.system("start https://facebook.com")

    elif "open WhatsApp" in c or "WhatsApp" in c:
        speak("Opening WhatsApp")
        os.system("start https://whatsapp.com")

    elif "open messenger" in c or "messenger" in c:
        speak("Opening Messenger")
        os.system("start https://messenger.com")

if __name__ == "__main__":
    speak("Initializing Jarvis...")

    while True:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening for wake word 'Jarvis'...")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, phrase_time_limit=10)

        try:
            command = r.recognize_google(audio)
            command = command.lower()
            print(f"Wake word heard: {command}")

            if "jarvis" in command:
                speak("Yes, I am listening.")
                print("Jarvis activated.")

                # Now listen for the actual command
                with sr.Microphone() as source:
                    print("Listening for your command...")
                    r.adjust_for_ambient_noise(source)
                    audio = r.listen(source, timeout=15, phrase_time_limit=10)

                try:
                    command = r.recognize_google(audio)
                    print(f"Command received: {command}")
                    processCommand(command)
                except Exception as e:
                    print(f"Error recognizing command: {e}")
                    speak("Sorry, I didn’t catch that.")

        except sr.UnknownValueError:
            print("Could not understand wake word.")
        except sr.RequestError as e:
            print(f"Request error: {e}")

