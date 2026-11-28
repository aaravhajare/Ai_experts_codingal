
import speech_recognition as sr
import pyttsx3
from googletrans import Translator


def speak(text, language="en"):

    engine = pyttsx3.init()

    engine.setProperty("rate", 150)

    voices = engine.getProperty("voices")

    if language == "en":
        engine.setProperty("voice", voices[0].id)
    else:
        engine.setProperty("voice", voices[1].id)

    engine.say(text)

    engine.runAndWait()


def speech_to_text():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Speak in English")

        audio = recognizer.listen(source)

    try:

        print("Recognizing speech")

        text = recognizer.recognize_google(
            audio, language="en-US"
        )

        print("You said:", text)

        return text

    except sr.UnknownValueError:
        print("Could not understand the audio")

    except sr.RequestError as e:
        print("API error:", e)

    return ""


def translate_text(text, target_language="es"):

    translator = Translator()

    translation = translator.translate(
        text, dest=target_language
    )

    print("Translated Text:", translation.text)

    return translation.text


def display_lang_opt():

    print("Available Languages")

    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")

    choice = input("Please select a language (1-8): ")

    lang_dict = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }

    return lang_dict.get(choice, "hi")


def main():

    target_lang = display_lang_opt()

    original = speech_to_text()

    if original:

        translated_text = translate_text(
            original,
            target_language=target_lang
        )

        speak(translated_text, language=target_lang)

        print("Translation spoken out")


if __name__ == "__main__":

    main()
