
import speech_recognition as sr
import pyttsx3
from datetime import datetime
import webbrowser
import subprocess

def speak(text) :

    engine = pyttsx3.init()

    engine.setProperty("rate" , 150)

    print(text)

    engine.say(text)

    engine.runAndWait()



def get_audio() :

    r = sr.Recognizer()

    with sr.Microphone() as source :

        print("Speeak in your Mic")

        audio = r.listen(source)

        try :

            command = r.recognize_google(audio)

            print(f"You said : {command}")

            return command.lower()

        except sr.UnknownValueError :

            print("Could not understand the audio")

        except sr.RequestError as e :

            print(f"Api error : {e}")


def response(command) :

    if "hello" in command :

        speak("Hi there ! How can I hep you today")


    elif "your name" in command :
        speak("Hi I am an Voice assistant")

    elif "time" in command :

        now = datetime.now().strftime("%H:%M")

        speak(f"The time is {now}")

    elif "who are you" in command :
        print("Hi I am an Basic Voice assistant")

    elif "open youtube" in command :

        webbrowser.open("https://www.youtube.com/")
        speak("Opening Youtube")

    elif "open notepad" in command :

        notepad_process = subprocess.Popen(["notepad.exe"])
        speak("opening notepad")

    elif "close notepad" in command :
    
            notepad_process.terminate()
            speak("closing notepad")
    
    elif "open new tab" in command:

        webbrowser.open("https://www.google.com/")

    

    elif "exit" in command or "stop" in command :

        speak("Good Bye")

        return False

    else :

        speak("I can't understand that")

    return True

def main():

    speak("VOice assistant activated. Say something")

    while True :

        command = get_audio()

        if command and not response(command) :

            break

if __name__ == "__main__" :

    main()