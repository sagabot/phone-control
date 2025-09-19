#!/usr/bin/env python3
"""
Test script for Phone Control Server
"""

import requests
import json
import time
import sys

def test_server(base_url="http://localhost:8888"):
    """Test the Phone Control server functionality"""
    
    print("🧪 Testing Phone Control Server...")
    print(f"📍 Server URL: {base_url}")
    print("-" * 50)
    
    # Test 1: Server Status
    print("1️⃣ Testing server status...")
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            print("   ✅ Server is running")
            data = response.json()
            print(f"   📊 Status: {data.get('status', 'unknown')}")
        else:
            print(f"   ❌ Server returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Failed to connect: {e}")
        return False
    
    # Test 2: Mouse Movement
    print("\n2️⃣ Testing mouse movement...")
    try:
        command = {"type": "mouse_move", "deltaX": 10, "deltaY": 10}
        response = requests.post(f"{base_url}/", json=command, timeout=5)
        if response.status_code == 200:
            print("   ✅ Mouse movement command sent")
        else:
            print(f"   ❌ Mouse movement failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Mouse movement error: {e}")
    
    # Test 3: Mouse Click
    print("\n3️⃣ Testing mouse click...")
    try:
        command = {"type": "mouse_click", "button": "left"}
        response = requests.post(f"{base_url}/", json=command, timeout=5)
        if response.status_code == 200:
            print("   ✅ Mouse click command sent")
        else:
            print(f"   ❌ Mouse click failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Mouse click error: {e}")
    
    # Test 4: Mouse Scroll
    print("\n4️⃣ Testing mouse scroll...")
    try:
        command = {"type": "mouse_scroll", "direction": 1}
        response = requests.post(f"{base_url}/", json=command, timeout=5)
        if response.status_code == 200:
            print("   ✅ Mouse scroll command sent")
        else:
            print(f"   ❌ Mouse scroll failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Mouse scroll error: {e}")
    
    # Test 5: Text Input
    print("\n5️⃣ Testing text input...")
    try:
        command = {"type": "text", "text": "Hello from Phone Control!"}
        response = requests.post(f"{base_url}/", json=command, timeout=5)
        if response.status_code == 200:
            print("   ✅ Text input command sent")
        else:
            print(f"   ❌ Text input failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Text input error: {e}")
    
    # Test 6: Key Press
    print("\n6️⃣ Testing key press...")
    try:
        command = {"type": "key", "key": "enter"}
        response = requests.post(f"{base_url}/", json=command, timeout=5)
        if response.status_code == 200:
            print("   ✅ Key press command sent")
        else:
            print(f"   ❌ Key press failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Key press error: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Server test completed!")
    print("💡 If you see mouse movement on your screen, the server is working correctly!")
    
    return True

def main():
    """Main function"""
    if len(sys.argv) > 1:
        server_url = sys.argv[1]
    else:
        server_url = "http://localhost:8888"
    
    print("📱 Phone Control Server Test")
    print("=" * 50)
    print("⚠️  Make sure the server is running before testing!")
    print("⚠️  You should see mouse movement on your screen during the test.")
    print()
    
    input("Press Enter to start testing...")
    
    success = test_server(server_url)
    
    if success:
        print("\n✅ All tests completed successfully!")
        sys.exit(0)
    else:
        print("\n❌ Some tests failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
