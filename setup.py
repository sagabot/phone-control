#!/usr/bin/env python3
"""
Setup script for Phone Control Server
"""

import subprocess
import sys
import os

def install_requirements():
    """Install Python requirements"""
    print("📦 Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"   Current version: {sys.version}")
        return False
    else:
        print(f"✅ Python {sys.version.split()[0]} is compatible!")
        return True

def create_desktop_shortcut():
    """Create desktop shortcut for easy server startup"""
    print("🖥️  Creating desktop shortcut...")
    
    if os.name == 'nt':  # Windows
        shortcut_content = f'''@echo off
cd /d "{os.getcwd()}"
python simple_server.py
pause
'''
        with open("start_phone_control.bat", "w") as f:
            f.write(shortcut_content)
        print("✅ Created start_phone_control.bat")
    else:  # macOS/Linux
        shortcut_content = f'''#!/bin/bash
cd "{os.getcwd()}"
python3 simple_server.py
'''
        with open("start_phone_control.sh", "w") as f:
            f.write(shortcut_content)
        os.chmod("start_phone_control.sh", 0o755)
        print("✅ Created start_phone_control.sh")

def main():
    """Main setup function"""
    print("📱 Phone Control Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Create desktop shortcut
    create_desktop_shortcut()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run the server: python simple_server.py")
    print("2. Note the IP address displayed")
    print("3. Install the Android APK on your phone")
    print("4. Enter the IP address in the app and connect!")
    
    print("\n💡 Quick start:")
    if os.name == 'nt':
        print("   Double-click start_phone_control.bat")
    else:
        print("   Run: ./start_phone_control.sh")

if __name__ == "__main__":
    main()
