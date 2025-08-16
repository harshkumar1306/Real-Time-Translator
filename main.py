from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from utils.asr import transcribe_audio
from utils.translate import translate_text
from utils.tts import synthesize_text
import tempfile
import os
import asyncio
import uuid
import base64

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    config = {
        "source_lang": "en",
        "target_lang": "hi",
        "tts_voice": "hi-IN-SwaraNeural"
    }
    buffer = bytearray()

    try:
        while True:
            data = await websocket.receive()

            if "bytes" in data:
                buffer.extend(data["bytes"])
            elif "text" in data and "end_of_audio" in data["text"]:
                # Save audio to temp file
                with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as tmp:
                    tmp.write(buffer)
                    audio_path = tmp.name

                buffer.clear()

                try:
                    transcript = transcribe_audio(audio_path)
                    translation = translate_text(transcript, config["target_lang"])
                    audio_base64 = await synthesize_text(translation, config["tts_voice"])

                    await websocket.send_json({
                        "transcript": transcript,
                        "translation": translation,
                        "tts_audio_base64": audio_base64
                    })
                finally:
                    os.remove(audio_path)

            elif "text" in data:
                text_data = data["text"]
                if text_data.startswith("{"):
                    try:
                        cfg = eval(text_data)
                        config.update(cfg)
                    except Exception:
                        pass

    except WebSocketDisconnect:
        print("Client disconnected")
