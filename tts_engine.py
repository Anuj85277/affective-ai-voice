import pyttsx3
import os

def speak(text, rate, volume, filename="output.wav"):
    engine = pyttsx3.init("sapi5")

    engine.setProperty("rate", rate)
    engine.setProperty("volume", volume)

    engine.say(text)
    engine.save_to_file(text, filename)

    engine.runAndWait()

    print(f"🔊 Audio saved as {filename}")
