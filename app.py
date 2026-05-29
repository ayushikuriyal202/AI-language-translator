import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

st.set_page_config(page_title="AI Translator", layout="centered")
st.title("AI Language Translation Tool")
st.write("CodeAlpha Internship - Task 1")
st.markdown("---")

languages = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Arabic": "ar",
    "Japanese": "ja"
}

col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Select Source Language:", list(languages.keys()), index=0)
with col2:
    target_lang = st.selectbox("Select Target Language:", list(languages.keys()), index=1)

user_text = st.text_area("Enter text to translate:", placeholder="Type your text here...")

st.markdown("---")

if st.button("Translate and Process", use_container_width=True):
    if user_text.strip() == "":
        st.warning("Please enter some text first!")
    elif source_lang == target_lang:
        st.warning("Source and Target languages must be different!")
    else:
        with st.spinner("Processing with AI..."):
            try:
                src_code = languages[source_lang]
                tgt_code = languages[target_lang]
                
                translated_text = GoogleTranslator(source=src_code, target=tgt_code).translate(user_text)
                
                st.success("Translated Output:")
                st.info(translated_text)
                
                st.write("Listen to Translation:")
                tts = gTTS(text=translated_text, lang=tgt_code, slow=False)
                tts.save("translated_audio.mp3")
                
                st.audio("translated_audio.mp3", format="audio/mp3")
                
                os.remove("translated_audio.mp3")
                
            except Exception as e:
                st.error(f"Error during translation: {e}")

st.caption("Tip: You can hover over the translated text block to see the built-in copy button.")