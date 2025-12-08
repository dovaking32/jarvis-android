from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import mainthread
import threading

KV = '''
BoxLayout:
    orientation: 'vertical'
    padding: 20
    spacing: 10

    Label:
        text: 'Jarvis Assistant'
        font_size: '24sp'
        size_hint_y: None
        height: 60

    TextInput:
        id: input_box
        hint_text: 'Say or type something...'
        size_hint_y: None
        height: 120

    Button:
        text: 'Talk to Jarvis'
        size_hint_y: None
        height: 60
        on_release: app.respond()

    Label:
        id: output
        text: ''
        size_hint_y: None
        height: 200
'''

class JarvisApp(App):
    def build(self):
        return Builder.load_string(KV)

    def respond(self):
        text = self.root.ids.input_box.text.strip()
        if not text:
            return
        self.root.ids.output.text = "Jarvis: Thinking..."
        threading.Thread(target=self.reply, args=(text,), daemon=True).start()

    @mainthread
    def reply(self, text):
        self.root.ids.output.text = f"Jarvis: You said '{text}'. System online."

if __name__ == '__main__':
    JarvisApp().run()
