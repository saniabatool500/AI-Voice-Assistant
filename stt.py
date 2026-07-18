import whisper

print("Loading Whisper model...")

model = whisper.load_model("base")


def speech_to_text(audio_file):

    print("Converting Speech to Text...")

    result = model.transcribe(audio_file)

    return result["text"]