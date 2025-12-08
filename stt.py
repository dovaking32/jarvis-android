# STT (Speech-To-Text) placeholder.
# Right now it just simulates recognition.
# Later we can hook Android's SpeechRecognizer or VOSK.

import threading
import time

class STT:
    def start(self, callback):
        """Simulate listening: after 1s, return fake text."""
        def worker():
            time.sleep(1.0)
            callback("this is simulated voice input from the mic")
        threading.Thread(target=worker, daemon=True).start()
