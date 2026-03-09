"""
ai-audio-to-text — AI Audio Transcription Application
Model: whisper large-v3 via whisper.cpp
"""

import os
import tempfile
import streamlit as st
import openai

# ── Configuration ────────────────────────────────────────────────────────────
MODEL_SERVER_URL = os.getenv("MODEL_SERVER_URL", "http://localhost:8001/v1")
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "large-v3")

client = openai.OpenAI(base_url=MODEL_SERVER_URL, api_key="not-required")

# ── UI ────────────────────────────────────────────────────────────────────────
st.set_page_config(page_title="ai-audio-to-text", page_icon="🎙️", layout="centered")
st.title("🎙️ ai-audio-to-text")
st.caption(f"Whisper model: **{WHISPER_MODEL}** | Server: **whisper.cpp**")

uploaded = st.file_uploader(
    "Upload an audio file",
    type=["mp3", "wav", "m4a", "ogg", "flac", "webm"],
    help="Supports MP3, WAV, M4A, OGG, FLAC, WebM — max 25 MB",
)

language = st.selectbox(
    "Transcription language (leave 'auto' to detect automatically)",
    options=["auto", "en", "fr", "de", "es", "it", "pt", "hi", "ja", "zh"],
    index=0,
)

if uploaded and st.button("🔄 Transcribe", type="primary"):
    with st.spinner("Transcribing…"):
        try:
            # ── Security: sanitise file extension to allowlist before tempfile use
            ALLOWED_EXTENSIONS = {"mp3", "wav", "m4a", "ogg", "flac", "webm"}
            raw_ext = uploaded.name.rsplit(".", 1)[-1].lower() if "." in uploaded.name else ""
            safe_ext = raw_ext if raw_ext in ALLOWED_EXTENSIONS else "bin"

            with tempfile.NamedTemporaryFile(suffix=f".{safe_ext}", delete=False) as tmp:
                tmp.write(uploaded.read())
                tmp_path = tmp.name


            with open(tmp_path, "rb") as audio_file:
                kwargs = {"model": WHISPER_MODEL, "response_format": "verbose_json"}
                if language != "auto":
                    kwargs["language"] = language
                transcript = client.audio.transcriptions.create(file=audio_file, **kwargs)

            st.success("✅ Transcription complete")
            st.text_area("Transcript", value=transcript.text, height=300)

            # Show word-level timestamps if available
            if hasattr(transcript, "segments") and transcript.segments:
                with st.expander("Detailed segments with timestamps"):
                    for seg in transcript.segments:
                        st.write(f"`[{seg.start:.1f}s → {seg.end:.1f}s]` {seg.text}")

            st.download_button("⬇️ Download transcript (.txt)", data=transcript.text, file_name=f"{uploaded.name}.txt")

        except Exception as exc:
            st.error(f"❌ Transcription failed: {exc}")
        finally:
            # ── Security: always clean up the temp audio file
            import os as _os
            if "tmp_path" in dir() and _os.path.exists(tmp_path):
                _os.unlink(tmp_path)


with st.sidebar:
    st.header("ℹ️ Info")
    st.text(f"Server URL: {MODEL_SERVER_URL}")
    st.text(f"Model:      {WHISPER_MODEL}")
    st.markdown("[whisper.cpp docs](https://github.com/ggerganov/whisper.cpp)")
