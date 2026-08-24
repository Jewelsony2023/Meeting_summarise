import os
from faster_whisper import WhisperModel

MODEL_SIZE = os.getenv("WHISPER_MODEL", "base")
_model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")


def transcribe(audio_path: str) -> str:
    segments, _info = _model.transcribe(audio_path, beam_size=5)
    return " ".join(seg.text.strip() for seg in segments)
