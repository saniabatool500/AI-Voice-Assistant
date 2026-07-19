from gtts import gTTS
import os
import uuid


def text_to_speech(text):

    # Audio folder create if not exists
    audio_folder = os.path.join("static", "audio")
    os.makedirs(audio_folder, exist_ok=True)

    # Unique file name
    filename = f"{uuid.uuid4().hex}.mp3"

    file_path = os.path.join(audio_folder, filename)

    # Convert text to speech
    tts = gTTS(
        text=text,
        lang="en"
    )

    tts.save(file_path)

    # Return browser path
    return f"/static/audio/{filename}"