# 📱 Phone Control

A powerful wireless mouse and keyboard control system that transforms your Android phone into a remote control for your laptop over WiFi. Perfect for presentations, media control, or when you need to control your computer from across the room!

![Phone Control Demo](https://img.shields.io/badge/Android-7.0%2B-green) ![Python](https://img.shields.io/badge/Python-3.7%2B-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

### 🖱️ **Advanced Mouse Control**
- **Full-Screen Mouse Pad**: Use your entire phone screen as a mouse pad
- **Precise Movement**: Adjustable sensitivity for both small and full-screen modes
- **Touch Gestures**: Drag to move, tap to click
- **Scroll Support**: Smooth scrolling in both directions
- **Left/Right Click**: Dedicated buttons for all mouse functions

### ⌨️ **Smart Keyboard Control**
- **Text Input**: Type and send text directly to your laptop
- **Special Keys**: Enter, Space, Backspace, Tab, Escape
- **Quick Access**: One-tap buttons for common keys

### 🌐 **Reliable Communication**
- **HTTP-Based**: Stable connection using HTTP instead of WebSockets
- **Low Latency**: Real-time control with minimal delay
- **Auto-Reconnect**: Robust connection handling
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 🚀 Quick Start

### 1. **Laptop Setup** (30 seconds)

```bash
# Clone the repository
git clone https://github.com/yourusername/phone-control.git
cd phone-control

# Install dependencies
pip install -r requirements.txt

# Start the server
python simple_server.py
```

The server will display your IP address (e.g., `192.168.1.35`)

### 2. **Android Setup** (1 minute)

1. **Download APK**: Get the latest APK from [Releases](https://github.com/yourusername/phone-control/releases)
2. **Install**: Enable "Install from Unknown Sources" and install the APK
3. **Connect**: Enter your laptop's IP address and port (8888)
4. **Start Controlling**: Tap "Connect" and enjoy!

### 3. **Alternative: Build from Source**

```bash
# Open in Android Studio
# Build → Build Bundle(s) / APK(s) → Build APK(s)
# Install the generated APK
```

## 📖 Usage Guide

### 🖱️ **Mouse Control**

#### Small Mouse Pad
- **Touch & Drag**: Move your finger to control the mouse cursor
- **Tap**: Single tap for left click
- **Buttons**: Use dedicated buttons for right click and scrolling

#### Full-Screen Mode
- **Tap "Full Screen Mouse Control"** to enter immersive mode
- **Entire Screen**: Use your whole phone as a mouse pad
- **Better Precision**: Larger area for more accurate control
- **Back Button**: Press back to exit full-screen mode

### ⌨️ **Keyboard Control**

#### Text Input
- Type in the text field
- Tap "Send Text" to type on your laptop
- Supports multi-line text

#### Special Keys
- **Enter**: New line
- **Space**: Space character
- **Backspace**: Delete character
- **Tab**: Tab indentation
- **Escape**: Escape key

## 🛠️ Technical Details

### **Architecture**
- **Android App**: Kotlin with Material Design
- **Python Server**: HTTP-based server with PyAutoGUI
- **Communication**: RESTful API over HTTP
- **Security**: Local network only (no internet required)

### **Network Requirements**
- Both devices on the same WiFi network
- No internet connection required
- Port 8888 must be available

### **Performance**
- **Latency**: < 50ms typical response time
- **Battery**: Optimized for minimal battery usage
- **Memory**: Lightweight app (~10MB)

## 🔧 Troubleshooting

### **Connection Issues**
| Problem | Solution |
|---------|----------|
| "Connection Failed" | Check IP address and ensure both devices are on same WiFi |
| "Server not responding" | Verify Python server is running and port 8888 is open |
| "App crashes" | Ensure Android 7.0+ and sufficient storage space |

### **Mouse Control Issues**
| Problem | Solution |
|---------|----------|
| Too sensitive | Use full-screen mode for better control |
| Not responsive | Check WiFi signal strength |
| Cursor jumps | Restart the app and reconnect |

### **Firewall Issues**
```bash
# Windows
netsh advfirewall firewall add rule name="Phone Control" dir=in action=allow protocol=TCP localport=8888

# macOS/Linux
sudo ufw allow 8888
```

## 📱 Screenshots

| Main Interface | Full-Screen Mode | Connection Settings |
|----------------|------------------|-------------------|
| ![Main](screenshots/main.png) | ![Fullscreen](screenshots/fullscreen.png) | ![Settings](screenshots/settings.png) |

## 🛡️ Security & Privacy

- **Local Network Only**: No data leaves your local network
- **No Internet Required**: Works completely offline
- **No Data Collection**: No personal information is stored or transmitted
- **Open Source**: Full source code available for review

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### **Development Setup**
```bash
# Android Development
1. Open project in Android Studio
2. Sync Gradle files
3. Run on device or emulator

# Python Server Development
1. Install dependencies: pip install -r requirements.txt
2. Run: python simple_server.py
3. Test: python test_server.py
```

## 📋 Requirements

### **Laptop**
- Python 3.7 or higher
- Windows 10+, macOS 10.14+, or Linux
- WiFi connection
- 50MB free disk space

### **Android Phone**
- Android 7.0 (API level 24) or higher
- WiFi connection
- 20MB free storage
- Touch screen

## 📦 Dependencies

### **Python Server**
- `websockets==12.0` - WebSocket communication
- `pyautogui==0.9.54` - Mouse and keyboard automation
- `pyperclip==1.8.2` - Clipboard operations

### **Android App**
- `OkHttp 4.12.0` - HTTP client
- `Gson 2.10.1` - JSON serialization
- `Material Design Components` - Modern UI

## 🗺️ Roadmap

- [ ] **Multi-device support** - Control multiple computers
- [ ] **Custom gestures** - Swipe gestures for special functions
- [ ] **Voice control** - Voice commands for hands-free operation
- [ ] **File transfer** - Send files between phone and laptop
- [ ] **Screen sharing** - View laptop screen on phone
- [ ] **Dark mode** - Dark theme for the app

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **PyAutoGUI** for cross-platform automation
- **Material Design** for beautiful UI components
- **OkHttp** for reliable networking
- **Contributors** who help improve this project

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/phone-control/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/phone-control/discussions)
- **Email**: your.email@example.com

---

**⭐ If you find this project useful, please give it a star on GitHub!**

Made with ❤️ for the open source community



