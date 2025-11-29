import wave
import json
import os
import sys
from vosk import Model, KaldiRecognizer
from translator.text_translator import translate_text

if hasattr(sys, '_MEIPASS'):
    model_path = os.path.join(sys._MEIPASS, "models", "vosk", "en", "model")
else:
    model_path = os.path.join(os.path.dirname(__file__), "..", "models", "vosk", "en", "model")


if not os.path.exists(model_path):
    raise FileNotFoundError(f"Vosk model not found at: {model_path}")

model = Model(model_path)

def transcribe_and_translate(audio_path):
    try:
        wf = wave.open(audio_path, "rb")
    except Exception as e:
        return f"Failed to open audio file: {e}"

    if wf.getnchannels() != 1 or wf.getsampwidth() != 2:
        wf.close()
        return "Audio must be mono WAV 16-bit PCM."

    rec = KaldiRecognizer(model, wf.getframerate())
    text = ""

    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text += result.get("text", "") + " "

    result = json.loads(rec.FinalResult())
    text += result.get("text", "")
    wf.close()

    if not text.strip():
        return "No speech recognized."

    try:
        return translate_text(text.strip())
    except Exception as e:
        return f"Translation failed: {e}"
