import edge_tts
import base64

async def synthesize_text(text, voice="en-IN-SwaraNeural"):
    try:
        communicate = edge_tts.Communicate(text=text, voice=voice)
        chunks = [chunk async for chunk in communicate.stream() if chunk["type"] == "audio"]
        audio_bytes = b"".join([c["data"] for c in chunks])
        return base64.b64encode(audio_bytes).decode("utf-8")
    except Exception as e:
        print("TTS error:", e)
        return ""
