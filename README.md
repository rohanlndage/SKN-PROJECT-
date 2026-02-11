# 🎤 VoiceBridge Enterprise - Complete Voice Assistant System

**Fully offline, voice-activated assistive application for visually impaired users**

---

## 📋 **COMPLETE SYSTEM FLOW**

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: System Startup (Laptop/PC boots up)                │
│ ↓                                                           │
│ background_listener.py runs automatically in background     │
│ - Always listening for wake word                           │
│ - Low resource usage                                       │
│ - No UI visible                                            │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: User Activation                                    │
│ USER SAYS: "Hey VoiceBridge"                               │
│ (Can be blind user, app opens automatically)              │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: App Launches Automatically                         │
│ - Tkinter window opens (Big text, high contrast)          │
│ - Audio: "VoiceBridge activated. Say your command"        │
│ - Shows: "🎤 LISTENING..."                                 │
│ - Displays available commands on screen                   │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: Voice Commands Accepted                            │
│ USER CAN SAY:                                              │
│ • "Save note" → Dictate → Saves to data.json              │
│ • "Read note" → Reads last note aloud                     │
│ • "Send SOS" → Emergency alert with GPS                   │
│ • "Send SMS" → Choose contact → Dictate message           │
│ • "Exit" → Closes app (background continues listening)    │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 5: Data Storage & Feedback                            │
│ - Every action saved to data.json with timestamp          │
│ - Audio confirmation for every command                     │
│ - Visual status updates (for sighted caregivers)          │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│ STEP 6: Dashboard Monitoring (Optional)                    │
│ - Caregiver/Admin opens dashboard in browser              │
│ - Runs: streamlit run dashboard.py                        │
│ - Shows: All notes, SOS alerts, SMS logs                  │
│ - Real-time analytics and export options                  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎯 **PROJECT STRUCTURE**

```
voicebridge-enterprise/
│
├── background_listener.py    # Always-on wake word detector
├── voicebridge_app.py        # Main Tkinter UI application
├── dashboard.py              # Streamlit admin dashboard
├── setup_autostart.py        # Auto-start configuration
├── requirements.txt          # Python dependencies
├── data.json                 # Auto-generated data storage
└── README.md                 # This file
```

---

## ⚡ **QUICK START GUIDE**

### **1. Installation (First Time Only)**

```bash
# Install all dependencies
pip install -r requirements.txt

# For Windows users - install PyAudio separately if needed:
pip install pipwin
pipwin install pyaudio

# For Linux users:
sudo apt-get install portaudio19-dev python3-pyaudio
pip install -r requirements.txt

# For macOS users:
brew install portaudio
pip install -r requirements.txt
```

### **2. Setup Auto-Start (Optional but Recommended)**

```bash
# Run setup to start background listener on boot
python setup_autostart.py
```

This makes VoiceBridge start automatically when your computer boots.

---

## 🚀 **HOW TO RUN**

### **Method 1: Auto-Start (After setup_autostart.py)**

1. **Restart your computer** OR run:
```bash
python background_listener.py
```

2. **Say: "Hey VoiceBridge"** - App opens automatically!

3. **Give voice commands** - Save notes, send SOS, etc.

---

### **Method 2: Manual Start**

#### **Terminal 1: Start Background Listener**
```bash
python background_listener.py
```

**What you'll see:**
```
[Background] VoiceBridge Background Listener Started
[Background] Say 'Hey VoiceBridge' to launch the app
Speaking: Background listener active
```

#### **Then Say: "Hey VoiceBridge"**

The Tkinter app will automatically open!

---

#### **Terminal 2: Start Dashboard (Optional - for caregivers)**
```bash
streamlit run dashboard.py
```

Browser opens automatically showing:
- Real-time logs
- Notes history
- SOS alerts
- SMS messages
- Analytics

---

## 🎙️ **VOICE COMMANDS**

Once you say **"Hey VoiceBridge"** and the app opens, use these commands:

| Command | What Happens |
|---------|-------------|
| **"Save note"** | App asks you to dictate → Saves with timestamp |
| **"Read note"** | Reads your last saved note aloud |
| **"Send SOS"** | Emergency alert with GPS coordinates |
| **"Send SMS"** | Choose contact → Dictate message → Saves log |
| **"Exit"** | Closes app (background listener continues) |

---

## 📱 **USER INTERFACE**

### **Tkinter Main App (For Blind Users)**
- ✅ **Large text** (32pt title, 24pt status, 18pt commands)
- ✅ **High contrast** (Dark background, bright text)
- ✅ **Color-coded status**:
  - 🟢 Green = Success
  - 🟡 Yellow = Listening
  - 🔵 Blue = Processing
  - 🔴 Red = SOS/Error
- ✅ **Audio feedback** for every action
- ✅ **Clear command list** displayed on screen

### **Streamlit Dashboard (For Caregivers/Admins)**
- 📊 Real-time metrics
- 📝 Notes log with export
- 🚨 SOS alerts history
- 📱 SMS message log
- 📈 Activity analytics
- ⚙️ System settings view

---

## 💾 **DATA STORAGE**

All data is stored in **data.json** with this structure:

```json
{
  "notes": [
    {
      "text": "Remember to take medicine",
      "timestamp": "2025-02-11 14:30:00"
    }
  ],
  "sos_alerts": [
    {
      "timestamp": "2025-02-11 15:00:00",
      "location": {"latitude": 18.5204, "longitude": 73.8567},
      "contact": "Emergency Contact: +1234567890",
      "type": "SOS"
    }
  ],
  "sms_log": [
    {
      "contact": "Mom",
      "message": "I'm okay, just checking in",
      "timestamp": "2025-02-11 14:45:00"
    }
  ],
  "emergency_contacts": ["Emergency Contact: +1234567890"],
  "contacts": ["Mom", "Dad", "Friend", "Doctor", "Ambulance"],
  "emergency_location": {"latitude": 18.5204, "longitude": 73.8567}
}
```

---

## 🔧 **CUSTOMIZATION**

### **Change Emergency Location**
Edit `data.json`:
```json
"emergency_location": {
  "latitude": YOUR_LATITUDE,
  "longitude": YOUR_LONGITUDE
}
```

### **Add/Edit Contacts**
Edit `data.json`:
```json
"contacts": ["Mom", "Dad", "Doctor", "Your Custom Contact"],
"emergency_contacts": ["Your Emergency Contact: +1234567890"]
```

---

## 🎭 **DEMO PRESENTATION TIPS (For Hackathon)**

### **Setup Before Demo:**
1. Start background listener in one terminal
2. Start dashboard in another terminal (visible to judges)
3. Have microphone ready and tested

### **Demo Flow:**
1. **Show dashboard** - "This monitors all activity"
2. **Say "Hey VoiceBridge"** - Tkinter app opens
3. **Save a note** - "Save note" → dictate → shows on dashboard
4. **Read the note** - "Read note" → audio plays back
5. **Send SOS** - "Send SOS" → alert appears on dashboard
6. **Send SMS** - "Send SMS" → choose contact → dictate message
7. **Show dashboard updates** - Everything logged in real-time
8. **Say "Exit"** - App closes gracefully

### **Key Points to Emphasize:**
- ✅ **100% offline** - No internet needed
- ✅ **Voice-first** - Starts with voice, operated by voice
- ✅ **Accessible** - Designed for blind users
- ✅ **Real-time monitoring** - Dashboard for caregivers
- ✅ **Emergency ready** - SOS with GPS coordinates

---

## 🐛 **TROUBLESHOOTING**

### **Microphone Not Working**
```bash
# Test microphone
python -m speech_recognition
# Say something - if it prints text, microphone works
```

### **PocketSphinx Not Recognizing**
- Speak clearly and slowly
- Reduce background noise
- Adjust microphone volume in system settings
- Try using trigger words: "hey", "voice", "bridge"

### **App Not Auto-Opening**
- Check background_listener.py is running
- Try saying wake word louder/clearer
- Check console for error messages

### **Tkinter Window Not Showing**
```bash
# Windows: Install tk
pip install tk

# Linux:
sudo apt-get install python3-tk

# macOS: (Should be pre-installed)
# If not: brew install python-tk
```

---

## 🔒 **PRIVACY & SECURITY**

- ✅ **All data stored locally** - No cloud upload
- ✅ **Offline processing** - No internet connection
- ✅ **User owns data** - data.json is fully accessible
- ✅ **No tracking** - No analytics sent anywhere

---

## 📞 **TECHNICAL SUPPORT**

### **Dependencies:**
- Python 3.8+
- SpeechRecognition 3.10.0
- pyttsx3 2.90
- pocketsphinx 5.0.0
- streamlit 1.28.0
- tkinter (usually pre-installed)

### **System Requirements:**
- Microphone (built-in or external)
- Speakers/headphones for audio feedback
- Windows 10+, macOS 10.14+, or Ubuntu 20.04+
- 4GB RAM minimum
- 500MB disk space

---

## 📈 **FUTURE ENHANCEMENTS**

- [ ] Real SMS integration (Twilio API)
- [ ] Voice biometric authentication
- [ ] Multi-language support
- [ ] AI-powered context awareness
- [ ] Smart home device integration
- [ ] Medication reminders
- [ ] Calendar integration
- [ ] Weather updates

---

## 📄 **LICENSE**

Open source - Free to use and modify

---

## 👥 **CREDITS**

Built for accessibility and independence of visually impaired users.

**VoiceBridge Enterprise** - Making technology accessible through voice.

---

## 🆘 **EMERGENCY USAGE**

For blind users in emergency:

1. **Say: "Hey VoiceBridge"** (app opens automatically)
2. **Say: "Send SOS"** (immediate alert with GPS)
3. **Emergency contact receives alert** (simulated in this version)

---

**Ready to empower visually impaired users with voice technology! 🎤✨**
