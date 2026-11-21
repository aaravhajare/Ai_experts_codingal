import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text , language = "en") :

    engine = pyttsx3.init()

    engine.setProperty("rate" , 150)

    voices = engine.getProperty("voices")

    if language == "en" :

        engine.setProperty("voice" , voices[0].id)

    else :

        engine.setProperty("voice" , voices[1].id)

    engine.say(text)

    engine.runAndWait()


def speech_to_text():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source :

        print("Please speak into your microphone")

        audio = recognizer.listen(source)

    try :

        print("Recognizing Sppech....")

        text = recognizer.recognize_google(audio , language = "en-US")

        print("You said : " , text)

        return text

    except sr.UnknownValueError :
        print("Could not unedrstand audio")

    except Exception as e :
        print("Api error : " , e)


    return ""


def translate_text(text , target_lang) :

    try :
        translator = Translator()

        translation = translator.translate(text , dest=target_lang)

        print(f"Translated text : {translation.text}")

        return translation.text

    except Exception as e:
        print("Translation error:", e)
        return ""



def display_lang_options() :

    print("available Translation languages : ")

    print("1. Hindi (hi)")

    print("2. Tamil (ta)")

    print("3. Telugu (te)")

    print("4. Bengali (bn)")

    print("5. Marathi (mr)")

    print("6. Gujarati (gu)")

    print("7. Malayalam (ml)")

    print("8. Punjabi (pa)")

    choice = input("Please select the target language n.o 1 - 8 :")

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

    return lang_dict.get(choice , "hi")


def main() :

    target_language = display_lang_options()

    og_text = speech_to_text()

    if og_text :

        translated_text = translate_text(og_text , target_lang=target_language)

        speak(translated_text , language=target_language)

        print("Translation successful")


if __name__ == "__main__" :
    main()