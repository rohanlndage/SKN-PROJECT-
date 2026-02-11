# import tkinter as tk
# from tkinter import font
# import speech_recognition as sr
# import pyttsx3
# import json
# import os
# from datetime import datetime
# import threading


# class VoiceBridgeApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("VoiceBridge - Voice Assistant")
#         self.root.geometry("800x600")
#         self.root.configure(bg='#1a1a2e')

#         self.recognizer = sr.Recognizer()
#         self.microphone = sr.Microphone()

#         self.engine = pyttsx3.init()
#         self.engine.setProperty('rate', 150)

#         self.data_file = 'data.json'
#         self.is_listening = False

#         self.initialize_data()
#         self.create_ui()

#         self.speak("VoiceBridge activated. Say your command")
#         self.start_listening()

#     # -------------------------
#     # DATA HANDLING
#     # -------------------------

#     def initialize_data(self):
#         if not os.path.exists(self.data_file):
#             initial_data = {
#                 'notes': [],
#                 'emergency_contacts': ['Emergency Contact: +1234567890'],
#                 'emergency_location': {'latitude': 18.5204, 'longitude': 73.8567},
#                 'contacts': ['Mom', 'Dad', 'Friend', 'Doctor', 'Ambulance'],
#                 'sms_log': [],
#                 'sos_alerts': []
#             }
#             with open(self.data_file, 'w') as f:
#                 json.dump(initial_data, f, indent=2)

#     def load_data(self):
#         with open(self.data_file, 'r') as f:
#             return json.load(f)

#     def save_data(self, data):
#         with open(self.data_file, 'w') as f:
#             json.dump(data, f, indent=2)

#     # -------------------------
#     # UI
#     # -------------------------

#     def create_ui(self):
#         title_font = font.Font(family='Arial', size=32, weight='bold')
#         status_font = font.Font(family='Arial', size=24)

#         tk.Label(
#             self.root,
#             text="🎤 VoiceBridge",
#             font=title_font,
#             bg='#1a1a2e',
#             fg='#00ff88'
#         ).pack(pady=30)

#         self.status_label = tk.Label(
#             self.root,
#             text="LISTENING...",
#             font=status_font,
#             bg='#1a1a2e',
#             fg='#ffaa00',
#             wraplength=700
#         )
#         self.status_label.pack(pady=20)

#     def update_status(self, text, color='#ffaa00'):
#         self.status_label.config(text=text, fg=color)
#         self.root.update()

#     # -------------------------
#     # SPEAK & LISTEN
#     # -------------------------

#     def speak(self, text):
#         print("Speaking:", text)
#         self.engine.say(text)
#         self.engine.runAndWait()

#     def listen(self, timeout=5):
#         with self.microphone as source:
#             self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
#             try:
#                 audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
#                 text = self.recognizer.recognize_google(audio)
#                 print("Heard:", text)
#                 return text.lower()
#             except:
#                 return None

#     # -------------------------
#     # COMMANDS
#     # -------------------------

#     def save_note(self):
#         self.speak("Please dictate your note")
#         note = self.listen(timeout=15)

#         if note:
#             data = self.load_data()
#             data['notes'].append({
#                 'text': note,
#                 'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#             })
#             self.save_data(data)
#             self.speak("Note saved")
#             self.update_status("✅ Note saved", '#00ff88')
#         else:
#             self.speak("No note detected")

#     def read_note(self):
#         data = self.load_data()
#         if data['notes']:
#             last = data['notes'][-1]
#             self.speak(f"Last note says {last['text']}")
#             self.update_status("📖 Reading note", '#00ff88')
#         else:
#             self.speak("No notes available")

#     def send_sos(self):
#         data = self.load_data()
#         data['sos_alerts'].append({
#             'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
#             'location': data['emergency_location']
#         })
#         self.save_data(data)
#         self.speak("SOS alert sent")
#         self.update_status("🚨 SOS SENT", '#ff3333')

#     def send_sms(self):
#         data = self.load_data()

#         self.speak("Say contact name")
#         contact = self.listen(timeout=5)

#         if not contact:
#             self.speak("Contact not detected")
#             return

#         self.speak("Dictate your message")
#         message = self.listen(timeout=15)

#         if message:
#             data['sms_log'].append({
#                 'contact': contact,
#                 'message': message,
#                 'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#             })
#             self.save_data(data)
#             self.speak(f"Message sent to {contact}")
#             self.update_status("📱 SMS Sent", '#00ff88')
#         else:
#             self.speak("Message not detected")

#     # -------------------------
#     # COMMAND PROCESSING
#     # -------------------------

#     def process_command(self, command):
#         if not command:
#             return True

#         if "save note" in command:
#             self.save_note()

#         elif "read note" in command:
#             self.read_note()

#         elif "sos" in command or "help" in command:
#             self.send_sos()

#         elif "sms" in command:
#             self.send_sms()

#         elif "exit" in command:
#             self.speak("Goodbye")
#             self.root.after(2000, self.root.destroy)
#             return False

#         return True

#     # -------------------------
#     # LISTEN LOOP
#     # -------------------------

#     def listening_loop(self):
#         while self.is_listening:
#             self.update_status("🎤 Listening...", '#ffaa00')
#             command = self.listen(timeout=8)

#             if command:
#                 self.process_command(command)

#     def start_listening(self):
#         self.is_listening = True
#         threading.Thread(target=self.listening_loop, daemon=True).start()


# def main():
#     root = tk.Tk()
#     app = VoiceBridgeApp(root)
#     root.mainloop()


# if __name__ == "__main__":
#     main()

import tkinter as tk
from tkinter import font
import speech_recognition as sr
import pyttsx3
import json
import os
from datetime import datetime
import threading


class VoiceBridgeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("VoiceBridge - Voice Assistant")
        self.root.geometry("800x600")
        self.root.configure(bg='#1a1a2e')

        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        # Calibrate once
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)

        self.data_file = 'data.json'
        self.is_listening = True

        self.initialize_data()
        self.create_ui()

        self.speak("VoiceBridge activated. Say your command")
        self.start_listening()

    # ---------------- DATA ----------------

    def initialize_data(self):
        if not os.path.exists(self.data_file):
            initial_data = {
                'notes': [],
                'emergency_contacts': ['Emergency Contact: +1234567890'],
                'emergency_location': {'latitude': 18.5204, 'longitude': 73.8567},
                'contacts': ['Mom', 'Dad', 'Friend', 'Doctor'],
                'sms_log': [],
                'sos_alerts': []
            }
            with open(self.data_file, 'w') as f:
                json.dump(initial_data, f, indent=2)

    def load_data(self):
        with open(self.data_file, 'r') as f:
            return json.load(f)

    def save_data(self, data):
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)

    # ---------------- UI ----------------

    def create_ui(self):
        title_font = font.Font(family='Arial', size=32, weight='bold')
        status_font = font.Font(family='Arial', size=24)
        command_font = font.Font(family='Arial', size=18)

        tk.Label(
            self.root,
            text="🎤 VoiceBridge",
            font=title_font,
            bg='#1a1a2e',
            fg='#00ff88'
        ).pack(pady=30)

        self.status_label = tk.Label(
            self.root,
            text="LISTENING...",
            font=status_font,
            bg='#1a1a2e',
            fg='#ffaa00'
        )
        self.status_label.pack(pady=20)

        separator = tk.Frame(self.root, height=2, bg='#00ff88')
        separator.pack(fill='x', padx=50, pady=20)

        commands_frame = tk.Frame(self.root, bg='#1a1a2e')
        commands_frame.pack(pady=20)

        tk.Label(
            commands_frame,
            text="Available Commands:",
            font=command_font,
            bg='#1a1a2e',
            fg='#ffffff'
        ).pack()

        commands = [
            "💾 Save note",
            "📖 Read note",
            "🚨 Send SOS",
            "📱 Send SMS",
            "❌ Exit"
        ]

        for cmd in commands:
            tk.Label(
                commands_frame,
                text=cmd,
                font=('Arial', 16),
                bg='#1a1a2e',
                fg='#cccccc'
            ).pack(anchor='w', padx=20, pady=5)

    def update_status(self, text, color='#ffaa00'):
        self.status_label.config(text=text, fg=color)
        self.root.update()

    # ---------------- SPEECH ----------------

    def speak(self, text):
        print("Speaking:", text)
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self, timeout=6):
        with self.microphone as source:
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=6)
                text = self.recognizer.recognize_google(audio)
                print("Heard:", text)
                return text.lower()
            except:
                return None

    # ---------------- COMMANDS ----------------

    def save_note(self):
        self.speak("Please dictate your note")
        note = self.listen(12)

        if note:
            data = self.load_data()
            data['notes'].append({
                'text': note,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            self.save_data(data)
            self.speak("Note saved")
            self.update_status("Note saved", '#00ff88')

    def read_note(self):
        data = self.load_data()
        if data['notes']:
            note = data['notes'][-1]
            self.speak(f"Last note says {note['text']}")
        else:
            self.speak("No notes available")

    def send_sos(self):
        data = self.load_data()

        contact = data['emergency_contacts'][0]
        location = data['emergency_location']

        data['sos_alerts'].append({
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'location': location,
            'contact': contact
        })

        self.save_data(data)

        self.speak(
            f"SOS alert sent to {contact}. "
            f"Location latitude {location['latitude']}, longitude {location['longitude']}"
        )

        self.update_status("SOS SENT", '#ff3333')

    def send_sms(self):
        data = self.load_data()

        self.speak("Say contact name")
        contact = self.listen(5)

        if not contact:
            return

        self.speak("Dictate your message")
        message = self.listen(12)

        if message:
            data['sms_log'].append({
                'contact': contact,
                'message': message,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            self.save_data(data)
            self.speak(f"Message sent to {contact}")

    # ---------------- MAIN LOOP ----------------

    def process_command(self, command):
        if not command:
            return

        if "save note" in command:
            self.save_note()

        elif "read note" in command:
            self.read_note()

        elif "sos" in command:
            self.send_sos()

        elif "sms" in command:
            self.send_sms()

        elif "exit" in command:
            self.speak("Goodbye")
            self.root.after(2000, self.root.destroy)

    def listening_loop(self):
        while self.is_listening:
            self.update_status("Listening...", '#ffaa00')
            command = self.listen()
            if command:
                self.process_command(command)

    def start_listening(self):
        threading.Thread(target=self.listening_loop, daemon=True).start()


def main():
    root = tk.Tk()
    app = VoiceBridgeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
