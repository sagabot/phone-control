package com.phonecontrol.app.network

import com.google.gson.Gson
import okhttp3.*
import java.io.IOException
import java.util.concurrent.TimeUnit

class ControlClient {
    
    private val gson = Gson()
    private var client: OkHttpClient? = null
    private var webSocket: WebSocket? = null
    private var isConnected = false
    private var connectionCallback: ((Boolean) -> Unit)? = null
    
    fun connect(ipAddress: String, port: Int): Boolean {
        try {
            client = OkHttpClient.Builder()
                .connectTimeout(10, TimeUnit.SECONDS)
                .readTimeout(10, TimeUnit.SECONDS)
                .writeTimeout(10, TimeUnit.SECONDS)
                .build()
            
            val request = Request.Builder()
                .url("ws://$ipAddress:$port/ws")
                .build()
            
            var connectionEstablished = false
            
            webSocket = client?.newWebSocket(request, object : WebSocketListener() {
                override fun onOpen(webSocket: WebSocket, response: Response) {
                    isConnected = true
                    connectionEstablished = true
                    connectionCallback?.invoke(true)
                }
                
                override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) {
                    isConnected = false
                    connectionEstablished = false
                    connectionCallback?.invoke(false)
                }
                
                override fun onClosed(webSocket: WebSocket, code: Int, reason: String) {
                    isConnected = false
                    connectionEstablished = false
                }
                
                override fun onMessage(webSocket: WebSocket, text: String) {
                    // Handle welcome message from server
                    if (text.contains("welcome")) {
                        // Connection confirmed
                    }
                }
            })
            
            // Wait for connection to establish with timeout
            var attempts = 0
            while (!connectionEstablished && attempts < 50) { // 5 seconds max
                Thread.sleep(100)
                attempts++
            }
            
            return connectionEstablished
            
        } catch (e: Exception) {
            return false
        }
    }
    
    fun disconnect() {
        webSocket?.close(1000, "Disconnecting")
        client?.dispatcher?.executorService?.shutdown()
        isConnected = false
    }
    
    fun sendMouseMove(deltaX: Int, deltaY: Int) {
        if (!isConnected) return
        
        val command = MouseMoveCommand("mouse_move", deltaX, deltaY)
        sendCommand(command)
    }
    
    fun sendMouseClick(button: String) {
        if (!isConnected) return
        
        val command = MouseClickCommand("mouse_click", button)
        sendCommand(command)
    }
    
    fun sendMouseScroll(direction: Int) {
        if (!isConnected) return
        
        val command = MouseScrollCommand("mouse_scroll", direction)
        sendCommand(command)
    }
    
    fun sendText(text: String) {
        if (!isConnected) return
        
        val command = TextCommand("text", text)
        sendCommand(command)
    }
    
    fun sendKey(key: String) {
        if (!isConnected) return
        
        val command = KeyCommand("key", key)
        sendCommand(command)
    }
    
    private fun sendCommand(command: Any) {
        try {
            if (!isConnected) return
            
            val json = gson.toJson(command)
            webSocket?.send(json)
        } catch (e: Exception) {
            // Handle error silently for now
        }
    }
    
    // Command data classes
    data class MouseMoveCommand(
        val type: String,
        val deltaX: Int,
        val deltaY: Int
    )
    
    data class MouseClickCommand(
        val type: String,
        val button: String
    )
    
    data class MouseScrollCommand(
        val type: String,
        val direction: Int
    )
    
    data class TextCommand(
        val type: String,
        val text: String
    )
    
    data class KeyCommand(
        val type: String,
        val key: String
    )
}



