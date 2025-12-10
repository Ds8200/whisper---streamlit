import whisper
import streamlit as st

# הגדרות עיצוב בסיסיות
st.set_page_config(
    page_title="Whisper Audio Transcriber",
    page_icon="🎤",
    layout="centered"
)

# CSS בסיסי לעיצוב מודרני ונעים
st.markdown("""
<style>
.container {
    padding: 20px;
    border-radius: 12px;
    background-color: #ffffff10;
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255,255,255,0.2);
    margin-top: 20px;
}
.transcription-box {
    padding: 15px;
    border-radius: 10px;
    background: #f7f7f7;
    color: #000;
    border: 1px solid #ddd;
    font-size: 1.1rem;
}
</style>
""", unsafe_allow_html=True)

# טוענים את המודל
model = whisper.load_model("small")

st.title("🎤 מערכת תמלול אודיו עם Whisper")
st.write("העלה קובץ שמע וקבל תמלול מדויק.")

with st.container():
    uploaded_file = st.file_uploader("העלה קובץ שמע", type=["mp3", "wav", "m4a"])

    if uploaded_file is not None:
        with open("temp_audio_file", "wb") as f:
            f.write(uploaded_file.read())

        st.info("⏳ מבצע תמלול... זה עלול לקחת מספר שניות.")

        result = model.transcribe("temp_audio_file")

        st.subheader("📄 תמלול מלא")
        st.markdown(f"<div class='transcription-box'>{result['text']}</div>", unsafe_allow_html=True)
