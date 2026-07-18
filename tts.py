from gtts import gTTS
from playsound import playsound
import os
import time


def speak(text):

    # Har baar nayi file banegi
    filename = f"response_{int(time.time())}.mp3"

    tts = gTTS(text=text, lang="en")

    tts.save(filename)

    try:
        playsound(filename)
    except:
        pass

    # Voice chalne ke baad file delete
    try:
        os.remove(filename)
    except:
        pass