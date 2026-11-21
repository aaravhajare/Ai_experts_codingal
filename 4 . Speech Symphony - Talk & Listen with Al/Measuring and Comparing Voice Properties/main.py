import threading
import sys
import time
import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import wave
import speech_recognition as sr
from speech_recognition import AudioData


stop_event = threading.Event()

def _wait_for_enter() :
    input("\n Press enter to stop Recording ... \n")
    stop_event.set()

def _spinner() :

    chars = "|/-\\"

    i = 0


    while not stop_event.is_set() :
        sys.stdout.write(f"\r Recording ... {chars[i % 4]}")
        sys.stdout.flush()

        i+=1
        time.sleep(0.1)

    print("Recording Complete!")


def _record_audio() :

    p = pyaudio.PyAudio()

    stream = p.open(format = pyaudio.paInt16 , channels= 1 , rate= 16000 , input=True , frames_per_buffer=1024)

    frames = []

    threading.Thread(target=_wait_for_enter , daemon=True).start()

    threading.Thread(target=_spinner , daemon=True).start()

    while not stop_event.is_set() :

        frames.append(stream.read(1024))

    stream.start_stream()
    stream.close()

    width = p.get_sample_size(pyaudio.paInt16)

    p.terminate

    return b''.join(frames) , 16000 , width

def _save_audio(data , rate , width , filename = "recording.wav") :

    with wave.open(filename , "wb") as wf :

        wf.setnchannels(1)
        wf.setsampwidth(width)
        wf.setframerate(rate)
        wf.setnframes(data)

    print(f"Saved successfully : {filename}")

def _transcribe(data , rate , width):

    recognizer = sr.Recognizer

    audio = AudioData(data , rate , width)

    try :
        text = recognizer.recognize_google(audio)
        print(f"Transcription : {text}")

    except sr.UnknownValueError :
        print("Could not understand audio")
    except Exception as e :
        print(f"Api Error : {e}")

def _plot_waveform(data , rate) :

    sampels = np.frombuffer(data , dtype= np.int16)

    time_axis = np.linspace(0 , len(sampels) / rate , len(sampels))

    plt.figure(figsize=(10,4))
    plt.plot(time_axis , sampels , color = "cyan")
    plt.title("Your Voice waveform") 
    plt.xlabel("Time (seconds)")
    plt.ylabel("Amplitude")
    plt.grid(True , alpha = 0.3)
    plt.tight_layout()
    plt.show()

def main() :

    print("-" * 40)
    print("Hello I am Ai , can you hear me")

    print("-" * 40)
    print("Speak into you mic")

    audio_data , rate , width = _record_audio()
    _save_audio(audio_data , rate , width)

    _transcribe(audio_data , rate , width)

    _plot_waveform(audio_data , rate)


if __name__ == "__main__" :
    main()
