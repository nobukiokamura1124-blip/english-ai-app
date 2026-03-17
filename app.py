import streamlit as st
from openai import OpenAI
from gtts import gTTS
import tempfile
import os

client = OpenAI()

st.title("英会話AIアプリ（発音付き）")
st.write("英語を入力するとAI＋発音が聞けます")

user_input = st.text_input("You:")

if user_input:

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a friendly English teacher."},
            {"role": "user", "content": user_input}
        ]
    )

    reply = res.choices[0].message.content
    st.write("AI:", reply)

    st.write("🔊 入力の発音")
    tts_user = gTTS(text=user_input, lang="en")
    user_audio_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3").name
    tts_user.save(user_audio_path)
    st.audio(user_audio_path)

    st.write("🔊 AIの発音")
    tts_ai = gTTS(text=reply, lang="en")
    ai_audio_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3").name
    tts_ai.save(ai_audio_path)
    st.audio(ai_audio_path)