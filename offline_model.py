# Simple offline brain for Jarvis.
# No internet, just local Python logic.

class OfflineModel:
    def respond(self, text: str) -> str:
        t = text.lower()

        if "wifi" in t and "on" in t:
            return "Turning WiFi on (use the root buttons below)."
        if "wifi" in t and "off" in t:
            return "Turning WiFi off (use the root buttons below)."
        if "reboot" in t:
            return "If you really want to reboot, tap the root reboot button."

        if "hello" in t or "hi" in t:
            return "Jarvis: Hello, I am your offline assistant."
        if "who are you" in t:
            return "Jarvis: I'm your on-device assistant running on your phone."

        return f"Jarvis (offline): I heard you say: {text}"
