import streamlit as st
from record import record_audio
from stt import speech_to_text
from chatbot import ask_ai
from tts import speak

st.set_page_config(
    page_title="AI Voice Assistant",
    page_icon="🎤",
    layout="centered"
)

st.title("🎤 AI Voice Assistant")

st.write("Click the button and speak.")

if st.button("🎙️ Start Call"):

    with st.spinner("Listening..."):
        record_audio()

    text = speech_to_text("input.wav")

    st.success("You Said:")
    st.write(text)

    response = ask_ai(text)

    st.success("Assistant:")
    st.write(response)

    speak(response)