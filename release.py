#!/usr/bin/env python3
"""
Release script for Phone Control
"""

import os
import subprocess
import sys
from datetime import datetime

def build_apk():
    """Build the Android APK"""
    print("🔨 Building Android APK...")
    try:
        if os.name == 'nt':  # Windows
            subprocess.check_call(["./gradlew.bat", "assembleDebug"])
        else:  # macOS/Linux
            subprocess.check_call(["./gradlew", "assembleDebug"])
        print("✅ APK built successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to build APK: {e}")
        return False

def create_release_notes():
    """Create release notes"""
    print("📝 Creating release notes...")
    
    version = datetime.now().strftime("%Y.%m.%d")
    release_notes = f"""# Phone Control v{version}

## 🎉 What's New
- Full-screen mouse control mode
- Improved mouse sensitivity
- Better connection handling
- Enhanced user interface

## 🚀 Features
- **Mouse Control**: Touch pad for mouse movement, left/right click, scroll
- **Keyboard Control**: Text input and special keys
- **Full-Screen Mode**: Use entire phone screen as mouse pad
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 📱 Installation
1. Download the APK file
2. Enable "Install from Unknown Sources" on your Android device
3. Install the APK
4. Run the Python server on your laptop
5. Connect and start controlling!

## 🔧 Requirements
- Android 7.0+ (API level 24)
- Python 3.7+ on laptop
- Both devices on same WiFi network

## 📦 Files
- `app-debug.apk` - Android application
- `simple_server.py` - Python server
- `requirements.txt` - Python dependencies

## 🐛 Bug Reports
Please report issues on GitHub: https://github.com/yourusername/phone-control/issues

## 📄 License
MIT License - see LICENSE file for details
"""
    
    with open("RELEASE_NOTES.md", "w") as f:
        f.write(release_notes)
    
    print("✅ Release notes created!")

def create_release_package():
    """Create release package"""
    print("📦 Creating release package...")
    
    # Create release directory
    release_dir = "release"
    if not os.path.exists(release_dir):
        os.makedirs(release_dir)
    
    # Copy APK
    apk_source = "app/build/outputs/apk/debug/app-debug.apk"
    apk_dest = os.path.join(release_dir, "phone-control.apk")
    
    if os.path.exists(apk_source):
        import shutil
        shutil.copy2(apk_source, apk_dest)
        print(f"✅ APK copied to {apk_dest}")
    else:
        print("❌ APK not found! Run build first.")
        return False
    
    # Copy server files
    server_files = [
        "simple_server.py",
        "requirements.txt",
        "README.md",
        "LICENSE",
        "setup.py",
        "test_server.py"
    ]
    
    for file in server_files:
        if os.path.exists(file):
            shutil.copy2(file, release_dir)
            print(f"✅ {file} copied to release package")
    
    # Copy release notes
    shutil.copy2("RELEASE_NOTES.md", release_dir)
    
    print("✅ Release package created!")
    return True

def main():
    """Main release function"""
    print("🚀 Phone Control Release Builder")
    print("=" * 50)
    
    # Build APK
    if not build_apk():
        sys.exit(1)
    
    # Create release notes
    create_release_notes()
    
    # Create release package
    if not create_release_package():
        sys.exit(1)
    
    print("\n🎉 Release build completed!")
    print("\n📁 Release files:")
    print("   📱 phone-control.apk - Android app")
    print("   🐍 simple_server.py - Python server")
    print("   📋 requirements.txt - Dependencies")
    print("   📖 README.md - Documentation")
    print("   📄 LICENSE - License file")
    print("   🔧 setup.py - Setup script")
    print("   🧪 test_server.py - Test script")
    print("   📝 RELEASE_NOTES.md - Release notes")
    
    print("\n💡 Next steps:")
    print("1. Test the APK on your device")
    print("2. Create a GitHub release")
    print("3. Upload the release package")
    print("4. Share with the community!")

if __name__ == "__main__":
    main()
