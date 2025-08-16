from faster_whisper import WhisperModel

model = WhisperModel("base", device="cuda", compute_type="float16")

def transcribe_audio(audio_path):
    segments, _ = model.transcribe(audio_path)
    text = " ".join([seg.text for seg in segments])
    return text.strip()
