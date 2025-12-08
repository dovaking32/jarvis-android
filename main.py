from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import mainthread
import threading

from offline_model import OfflineModel
from tt_engine import speak
from stt import STT
from root_utils import reboot, toggle_wifi

KV = '''
<Root>:
    orientation: 'vertical'
    padding: 20
    spacing: 10

    Label:
        text: 'Jarvis Assistant (Offline + Root)'
        font_size: '22sp'
        size_hint_y: None
        height: 50

    TextInput:
        id: input_box
        hint_text: 'Say or type something...'
        size_hint_y: None
        height: 120

    BoxLayout:
        size_hint_y: None
        height: 50
        spacing: 10

        Button:
            text: '🎤 Voice'
            on_release: app.on_voice()

        Button:
            text: 'Send (Offline)'
            on_release: app.on_send_offline()

    Label:
        id: status
        text: 'Status: ready'
        size_hint_y: None
        height: 30

    Label:
        id: output
        text: ''
        text_size: self.width, None
        size_hint_y: None
        height: 160

    BoxLayout:
        size_hint_y: None
        height: 50
        spacing: 10

        Button:
            text: 'Root: Reboot'
            on_release: app.on_root_reboot()

        Button:
            text: 'Root: WiFi ON'
            on_release: app.on_root_wifi_on()

        Button:
            text: 'Root: WiFi OFF'
            on_release: app.on_root_wifi_off()
'''

class Root(BoxLayout):
    pass

class JarvisApp(App):
    def build(self):
        self.model = OfflineModel()
        self.stt = STT()
        return Builder.load_string(KV)

    def set_status(self, text):
        try:
            self.root.ids.status.text = f"Status: {text}"
        except Exception:
            pass

    # ---------- VOICE (STT) ----------

    def on_voice(self):
        """Start voice input → STT → fill box → answer."""
        self.set_status("listening (simulated)...")
        self.stt.start(self._on_stt_result)

    @mainthread
    def _on_stt_result(self, text):
        self.root.ids.input_box.text = text
        self.set_status("got voice, answering...")
        self.on_send_offline()

    # ---------- OFFLINE BRAIN ----------

    def on_send_offline(self):
        text = self.root.ids.input_box.text.strip()
        if not text:
            return
        self.set_status("thinking (offline)...")
        self.root.ids.output.text = "Jarvis: ..."

        def work():
            reply = self.model.respond(text)
            self._set_reply(reply)

        threading.Thread(target=work, daemon=True).start()

    @mainthread
    def _set_reply(self, reply):
        self.root.ids.output.text = reply
        speak(reply)
        self.set_status("ready")

    # ---------- ROOT CONTROLS ----------

    def on_root_reboot(self):
        self.set_status("reboot (root) requested...")
        out, err, code = reboot()
        self.root.ids.output.text = f"Reboot cmd exit={code}\n{out or err}"

    def on_root_wifi_on(self):
        self.set_status("root wifi on...")
        out, err, code = toggle_wifi(True)
        self.root.ids.output.text = f"WiFi ON exit={code}\n{out or err}"

    def on_root_wifi_off(self):
        self.set_status("root wifi off...")
        out, err, code = toggle_wifi(False)
        self.root.ids.output.text = f"WiFi OFF exit={code}\n{out or err}"

if __name__ == '__main__':
    JarvisApp().run()
