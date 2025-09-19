#!/usr/bin/env python3
"""
Phone Control Server
A Python server that receives commands from Android app and controls the laptop
"""

import asyncio
import json
import logging
import websockets
from websockets.server import WebSocketServerProtocol
import pyautogui
import pyperclip
import threading
import time
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Disable pyautogui failsafe for better control
pyautogui.FAILSAFE = False

class PhoneControlServer:
    def __init__(self, host: str = "0.0.0.0", port: int = 8888):
        self.host = host
        self.port = port
        self.clients = set()
        
    async def register_client(self, websocket: WebSocketServerProtocol):
        """Register a new client connection"""
        self.clients.add(websocket)
        logger.info(f"Client connected. Total clients: {len(self.clients)}")
        
    async def unregister_client(self, websocket: WebSocketServerProtocol):
        """Unregister a client connection"""
        self.clients.discard(websocket)
        logger.info(f"Client disconnected. Total clients: {len(self.clients)}")
        
    async def handle_client(self, websocket: WebSocketServerProtocol, path: str):
        """Handle individual client connections"""
        await self.register_client(websocket)
        try:
            # Send a welcome message to confirm connection
            await websocket.send(json.dumps({"type": "welcome", "message": "Connected to Phone Control Server"}))
            
            async for message in websocket:
                logger.debug(f"Received message: {message}")
                await self.process_command(message)
        except websockets.exceptions.ConnectionClosed:
            logger.info("Client disconnected normally")
        except Exception as e:
            logger.error(f"Error handling client: {e}")
        finally:
            await self.unregister_client(websocket)
            
    async def process_command(self, message: str):
        """Process incoming commands from clients"""
        try:
            command = json.loads(message)
            command_type = command.get("type")
            
            if command_type == "mouse_move":
                await self.handle_mouse_move(command)
            elif command_type == "mouse_click":
                await self.handle_mouse_click(command)
            elif command_type == "mouse_scroll":
                await self.handle_mouse_scroll(command)
            elif command_type == "text":
                await self.handle_text(command)
            elif command_type == "key":
                await self.handle_key(command)
            else:
                logger.warning(f"Unknown command type: {command_type}")
                
        except json.JSONDecodeError:
            logger.error("Invalid JSON received")
        except Exception as e:
            logger.error(f"Error processing command: {e}")
            
    async def handle_mouse_move(self, command: Dict[str, Any]):
        """Handle mouse movement commands"""
        delta_x = command.get("deltaX", 0)
        delta_y = command.get("deltaY", 0)
        
        # Get current mouse position and move relatively
        current_x, current_y = pyautogui.position()
        new_x = max(0, min(pyautogui.size().width, current_x + delta_x))
        new_y = max(0, min(pyautogui.size().height, current_y + delta_y))
        
        pyautogui.moveTo(new_x, new_y)
        logger.debug(f"Mouse moved to ({new_x}, {new_y})")
        
    async def handle_mouse_click(self, command: Dict[str, Any]):
        """Handle mouse click commands"""
        button = command.get("button", "left")
        
        if button == "left":
            pyautogui.click()
        elif button == "right":
            pyautogui.rightClick()
        elif button == "middle":
            pyautogui.middleClick()
            
        logger.debug(f"Mouse {button} click")
        
    async def handle_mouse_scroll(self, command: Dict[str, Any]):
        """Handle mouse scroll commands"""
        direction = command.get("direction", 0)
        scroll_amount = 3 if direction > 0 else -3
        
        pyautogui.scroll(scroll_amount)
        logger.debug(f"Mouse scrolled {scroll_amount}")
        
    async def handle_text(self, command: Dict[str, Any]):
        """Handle text input commands"""
        text = command.get("text", "")
        
        if text:
            # Use pyperclip for better text handling
            pyperclip.copy(text)
            pyautogui.hotkey('ctrl', 'v')
            logger.debug(f"Text sent: {text[:50]}...")
            
    async def handle_key(self, command: Dict[str, Any]):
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
            
    async def start_server(self):
        """Start the WebSocket server"""
        logger.info(f"Starting Phone Control Server on {self.host}:{self.port}")
        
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
        print(f"Phone Control Server Started!")
        print(f"Local IP: {local_ip}")
        print(f"Port: {self.port}")
        print(f"WebSocket URL: ws://{local_ip}:{self.port}/ws")
        print(f"{'='*50}")
        print(f"Enter this IP address in your Android app: {local_ip}")
        print(f"{'='*50}\n")
        
        async with websockets.serve(self.handle_client, self.host, self.port):
            logger.info("Server is running. Press Ctrl+C to stop.")
            await asyncio.Future()  # Run forever
            
    def run(self):
        """Run the server in the main thread"""
        try:
            asyncio.run(self.start_server())
        except KeyboardInterrupt:
            logger.info("Server stopped by user")
        except Exception as e:
            logger.error(f"Server error: {e}")

def main():
    """Main function to start the server"""
    print("Phone Control Server")
    print("Make sure your phone and laptop are on the same WiFi network!")
    print()
    
    # Get IP address input
    host = input("Enter server IP (press Enter for 0.0.0.0): ").strip()
    if not host:
        host = "0.0.0.0"
        
    # Get port input
    port_input = input("Enter port (press Enter for 8888): ").strip()
    try:
        port = int(port_input) if port_input else 8888
    except ValueError:
        port = 8888
        
    server = PhoneControlServer(host, port)
    server.run()

if __name__ == "__main__":
    main()



