# Real Android Speech-to-Text using Plyer
# Works on Android with Google Speech service

from plyer import speech
import threading

class STT:
    def start(self, callback):
        def listen():
            try:
                result = speech.recognize(timeout=5)
                if result:
                    callback(result)
                else:
                    callback("I didn't hear anything.")
            except Exception as e:
                callback(f"Speech error: {e}")

        threading.Thread(target=listen, daemon=True).start()
