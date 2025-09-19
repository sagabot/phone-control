#!/usr/bin/env python3
"""
Simple HTTP-based Phone Control Server
Uses HTTP POST requests instead of WebSockets for better compatibility
"""

import json
import logging
from http.server import HTTPServer, BaseHTTPRequestHandler
import pyautogui
import pyperclip
import threading
import time
from urllib.parse import urlparse, parse_qs

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Disable pyautogui failsafe for better control
pyautogui.FAILSAFE = False

class PhoneControlHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests - return server status"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = {
            "status": "running",
            "message": "Phone Control Server is running"
        }
        self.wfile.write(json.dumps(response).encode())
        
    def do_POST(self):
        """Handle POST requests - process control commands"""
        try:
            # Get content length
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            # Parse JSON command
            command = json.loads(post_data.decode('utf-8'))
            command_type = command.get("type")
            
            # Process command
            if command_type == "mouse_move":
                self.handle_mouse_move(command)
            elif command_type == "mouse_click":
                self.handle_mouse_click(command)
            elif command_type == "mouse_scroll":
                self.handle_mouse_scroll(command)
            elif command_type == "text":
                self.handle_text(command)
            elif command_type == "key":
                self.handle_key(command)
            else:
                logger.warning(f"Unknown command type: {command_type}")
            
            # Send success response
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {"status": "success", "command": command_type}
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            logger.error(f"Error processing command: {e}")
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {"status": "error", "message": str(e)}
            self.wfile.write(json.dumps(response).encode())
    
    def handle_mouse_move(self, command):
        """Handle mouse movement commands"""
        delta_x = command.get("deltaX", 0)
        delta_y = command.get("deltaY", 0)
        
        # Get current mouse position and move relatively
        current_x, current_y = pyautogui.position()
        new_x = max(0, min(pyautogui.size().width, current_x + delta_x))
        new_y = max(0, min(pyautogui.size().height, current_y + delta_y))
        
        pyautogui.moveTo(new_x, new_y)
        logger.debug(f"Mouse moved to ({new_x}, {new_y})")
        
    def handle_mouse_click(self, command):
        """Handle mouse click commands"""
        button = command.get("button", "left")
        
        if button == "left":
            pyautogui.click()
        elif button == "right":
            pyautogui.rightClick()
        elif button == "middle":
            pyautogui.middleClick()
            
        logger.debug(f"Mouse {button} click")
        
    def handle_mouse_scroll(self, command):
        """Handle mouse scroll commands"""
        direction = command.get("direction", 0)
        scroll_amount = 3 if direction > 0 else -3
        
        pyautogui.scroll(scroll_amount)
        logger.debug(f"Mouse scrolled {scroll_amount}")
        
    def handle_text(self, command):
        """Handle text input commands"""
        text = command.get("text", "")
        
        if text:
            # Use pyperclip for better text handling
            pyperclip.copy(text)
            pyautogui.hotkey('ctrl', 'v')
            logger.debug(f"Text sent: {text[:50]}...")
            
    def handle_key(self, command):
        """Handle special key commands"""
        key = command.get("key", "")
        
        key_mapping = {
            "enter": "enter",
            "space": "space",
            "backspace": "backspace",
            "tab": "tab",
            "escape": "esc",
            "ctrl": "ctrl",
            "alt": "alt",
            "shift": "shift"
        }
        
        if key in key_mapping:
            pyautogui.press(key_mapping[key])
            logger.debug(f"Key pressed: {key}")
        else:
            logger.warning(f"Unknown key: {key}")
    
    def log_message(self, format, *args):
        """Override to reduce log noise"""
        pass

def start_server(host="0.0.0.0", port=8888):
    """Start the HTTP server"""
    server_address = (host, port)
    httpd = HTTPServer(server_address, PhoneControlHandler)
    
    # Get local IP address for display
    import socket
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
    except Exception:
        local_ip = "127.0.0.1"
    finally:
        s.close()
    
    print(f"\n{'='*50}")
    print(f"Simple Phone Control Server Started!")
    print(f"Local IP: {local_ip}")
    print(f"Port: {port}")
    print(f"HTTP URL: http://{local_ip}:{port}")
    print(f"{'='*50}")
    print(f"Enter this IP address in your Android app: {local_ip}")
    print(f"Port: {port}")
    print(f"{'='*50}\n")
    
    logger.info(f"Server starting on {host}:{port}")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
        httpd.shutdown()

if __name__ == "__main__":
    print("Simple Phone Control Server")
    print("Make sure your phone and laptop are on the same WiFi network!")
    print()
    
    start_server()
