# ai-audio-to-text

> **Owner:** group:default/team-transformation | **System:** system:default/unisys | **Status:** Experimental

An AI-powered audio transcription application

## What It Does

Uploads audio files (MP3, WAV, M4A, OGG, FLAC, WebM) and returns accurate text transcriptions using OpenAI Whisper (`large-v3`).

**Model:** `whisper.cpp` — whisper `large-v3`

## Running Locally

```bash
pip install -r requirements.txt
# Start whisper.cpp server separately (default port 8001)
export MODEL_SERVER_URL=http://localhost:8001/v1
export WHISPER_MODEL=large-v3
streamlit run app.py
# → http://localhost:8501
```

## Whisper Model Sizes

| Model | Size | Speed | Accuracy |
|---|---|---|---|
| tiny.en | ~75MB | Fastest | Basic |
| base.en | ~145MB | Fast | Good |
| small.en | ~465MB | Moderate | Better |
| medium.en | ~1.5GB | Slow | High |
| large-v3 | ~3GB | Slowest | Best + multilingual |

## Deployment

Container: `jfrog.company.com/ai-apps/ai-audio-to-text`
Namespace: `development`
