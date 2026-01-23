import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# -------------------------
# Initial configuration
# -------------------------
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(
    page_title="Automatic Meeting Minutes",
    page_icon=":material/edit_document:",
    layout="centered",
)

# -------------------------
# Header / Hero section
# -------------------------
st.markdown("## :material/edit_document: Meeting Audio → Minutes")
st.markdown(
    "Turn recorded meeting summaries into **clear, structured meeting minutes** "
    "with key points and next stepsy."
)

# -------------------------
# Application logic
# -------------------------
def transcribe_audio(uploaded_file) -> str:
    """Convert audio to text using OpenAI speech-to-text."""
    transcription = client.audio.transcriptions.create(
        file=uploaded_file,
        model="whisper-1",
    )
    return transcription.text


def generate_minutes(transcript: str) -> str:
    """Generate structured meeting minutes from a transcript."""
    prompt = f"""
You are an assistant that writes professional meeting minutes.

From the following transcript, generate clear and concise meeting minutes
using exactly this format:

- KEY POINTS
  - ...
  - ...

- NEXT STEPS
  - ...

Transcript:
\"\"\"
{transcript}
\"\"\"
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert assistant specialized in writing meeting minutes."
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content


# -------------------------
# Input section
# -------------------------
with st.container():
    st.markdown("### :material/upload_file: Upload audio")

    audio_file = st.file_uploader(
        "Supported formats: MP3, WAV, M4A",
        type=["mp3", "wav", "m4a"],
        label_visibility="collapsed",
    )

    show_transcript = st.checkbox(
        ":material/article: Show full transcript after processing",
        value=False,
    )

    process_clicked = st.button(
        ":material/auto_fix_high: Generate meeting minutes",
        disabled=audio_file is None,
        use_container_width=True,
    )

# -------------------------
# Processing & Output
# -------------------------
if process_clicked:
    with st.spinner(":material/search: Transcribing and generating minutes..."):
        transcript = transcribe_audio(audio_file)
        minutes = generate_minutes(transcript)

    st.success(":material/check: Meeting minutes ready")

    st.divider()

    # -------------------------
    # Meeting minutes output
    # -------------------------
    st.markdown("### :material/description: Meeting Minutes")
    st.markdown(minutes)

    # -------------------------
    # Transcript (optional)
    # -------------------------
    if show_transcript:
        st.divider()
        st.markdown("### :material/notes: Full Transcript")
        st.text_area(
            label="Transcript",
            value=transcript,
            height=220,
        )
