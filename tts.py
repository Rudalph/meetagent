# tts.py
import pyttsx3
import os

def generate_tts(text):
    engine = pyttsx3.init()
    filename = f"audio/output.wav"
    engine.save_to_file(text, filename)
    engine.runAndWait()
    return filename
