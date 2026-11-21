
import asyncio

import speech_recognition as sr
import pyttsx3
from googletrans import Translator


def speak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)

    voices = engine.getProperty("voices")

    if voices:
        engine.setProperty("voice", voices[0].id)

    engine.say(text)
    engine.runAndWait()
    engine.stop()


def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Please speak in English...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        print("Recognizing speech...")
        text = recognizer.recognize_google(
            audio, language="en-US"
        )

        print(f"You said: {text}")
        return text

    except sr.UnknownValueError:
        print("Could not understand the audio.")

    except sr.RequestError as e:
        print(f"API error: {e}")

    return ""


async def translate_text(text, target_language="hi"):

    async with Translator() as translator:
        translation = await translator.translate(
            text, dest=target_language
        )

    print(f"Translated text: {translation.text}")

    return translation.text


def display_language():

    languages = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa",
    }

    print("\nAvailable translation options:")
    print("1. Hindi")
    print("2. Tamil")
    print("3. Telugu")
    print("4. Bengali")
    print("5. Marathi")
    print("6. Gujarati")
    print("7. Malayalam")
    print("8. Punjabi")

    choice = input("\nSelect a language (1-8): ")

    return languages.get(choice, "hi")


async def main():

    target_language = display_language()

    original_text = speech_to_text()

    if original_text:

        translated_text = await translate_text(
            original_text,
            target_language=target_language
        )

        print("\nSpeaking translated text...")

        speak(translated_text)

        print("Translation spoken out!")


if __name__ == "__main__":
    asyncio.run(main())
