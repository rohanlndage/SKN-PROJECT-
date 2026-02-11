import os
import sys
import platform

def setup_autostart_windows():
    import winreg
    script_path = os.path.abspath('background_listener.py')
    python_path = sys.executable
    
    command = f'"{python_path}" "{script_path}"'
    
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, "VoiceBridge", 0, winreg.REG_SZ, command)
        winreg.CloseKey(key)
        print("✅ VoiceBridge added to Windows startup")
        print(f"Command: {command}")
        return True
    except Exception as e:
        print(f"❌ Error setting up Windows startup: {e}")
        return False

def setup_autostart_linux():
    home = os.path.expanduser("~")
    autostart_dir = os.path.join(home, ".config", "autostart")
    
    if not os.path.exists(autostart_dir):
        os.makedirs(autostart_dir)
    
    desktop_file = os.path.join(autostart_dir, "voicebridge.desktop")
    script_path = os.path.abspath('background_listener.py')
    python_path = sys.executable
    
    desktop_content = f"""[Desktop Entry]
Type=Application
Name=VoiceBridge Background Listener
Exec={python_path} {script_path}
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
"""
    
    try:
        with open(desktop_file, 'w') as f:
            f.write(desktop_content)
        os.chmod(desktop_file, 0o755)
        print("✅ VoiceBridge added to Linux startup")
        print(f"Desktop file: {desktop_file}")
        return True
    except Exception as e:
        print(f"❌ Error setting up Linux startup: {e}")
        return False

def setup_autostart_mac():
    home = os.path.expanduser("~")
    launch_agents = os.path.join(home, "Library", "LaunchAgents")
    
    if not os.path.exists(launch_agents):
        os.makedirs(launch_agents)
    
    plist_file = os.path.join(launch_agents, "com.voicebridge.listener.plist")
    script_path = os.path.abspath('background_listener.py')
    python_path = sys.executable
    
    plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.voicebridge.listener</string>
    <key>ProgramArguments</key>
    <array>
        <string>{python_path}</string>
        <string>{script_path}</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
</dict>
</plist>
"""
    
    try:
        with open(plist_file, 'w') as f:
            f.write(plist_content)
        os.system(f'launchctl load {plist_file}')
        print("✅ VoiceBridge added to macOS startup")
        print(f"Plist file: {plist_file}")
        return True
    except Exception as e:
        print(f"❌ Error setting up macOS startup: {e}")
        return False

def main():
    print("=" * 60)
    print("VoiceBridge Auto-Start Setup")
    print("=" * 60)
    print("\nThis will configure VoiceBridge to start automatically")
    print("when your computer boots up.\n")
    
    system = platform.system()
    
    print(f"Detected OS: {system}\n")
    
    if system == "Windows":
        success = setup_autostart_windows()
    elif system == "Linux":
        success = setup_autostart_linux()
    elif system == "Darwin":
        success = setup_autostart_mac()
    else:
        print(f"❌ Unsupported operating system: {system}")
        success = False
    
    if success:
        print("\n" + "=" * 60)
        print("✅ Setup Complete!")
        print("=" * 60)
        print("\nVoiceBridge will now start automatically when you login.")
        print("\nTo test immediately, run:")
        print("  python background_listener.py")
        print("\nThen say: 'Hey VoiceBridge'")
    else:
        print("\n" + "=" * 60)
        print("❌ Setup Failed")
        print("=" * 60)
        print("\nYou can manually run the background listener:")
        print("  python background_listener.py")

if __name__ == "__main__":
    main()
