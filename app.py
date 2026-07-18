from flask import Flask, render_template, jsonify
import threading

from record import record_audio
from stt import speech_to_text
from chatbot import ask_ai
from tts import speak

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start():

    try:
        # 1. Record user voice
        record_audio()

        # 2. Convert speech to text
        user_text = speech_to_text("input.wav")

        # 3. Get AI response
        ai_text = ask_ai(user_text)

        # 4. Speak in background
        threading.Thread(
            target=speak,
            args=(ai_text,),
            daemon=True
        ).start()

        # 5. Send text to browser
        return jsonify({
            "success": True,
            "user": user_text,
            "assistant": ai_text
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        })


@app.route("/new", methods=["GET"])
def new():

    return jsonify({
        "success": True,
        "user": "",
        "assistant": ""
    })


if __name__ == "__main__":
    app.run(
        debug=True,
        threaded=True
    )