try:
    from plyer import tts
except Exception:
    tts = None

def speak(text: str):
    """Speak text out loud if possible, else print."""
    if not text:
        return
    if tts:
        try:
            tts.speak(text)
        except Exception as e:
            print("TTS error:", e)
    else:
        print("TTS (fallback):", text)
