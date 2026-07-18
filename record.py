import sounddevice as sd
from scipy.io.wavfile import write

sample_rate = 44100
duration = 8


def record_audio():

    print("🎤 Speak now...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16",
        device=1
    )

    sd.wait()

    write("input.wav", sample_rate, recording)

    print("✅ Recording Finished!")