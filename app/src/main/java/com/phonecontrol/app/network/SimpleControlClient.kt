package com.phonecontrol.app.network

import com.google.gson.Gson
import okhttp3.*
import java.io.IOException
import java.util.concurrent.TimeUnit

class SimpleControlClient {
    
    private val gson = Gson()
    private var client: OkHttpClient? = null
    private var isConnected = false
    private var baseUrl: String = ""
    
    fun connect(ipAddress: String, port: Int): Boolean {
        try {
            baseUrl = "http://$ipAddress:$port"
            
            client = OkHttpClient.Builder()
                .connectTimeout(5, TimeUnit.SECONDS)
                .readTimeout(5, TimeUnit.SECONDS)
                .writeTimeout(5, TimeUnit.SECONDS)
                .build()
            
            // Test connection with a simple GET request
            val request = Request.Builder()
                .url("$baseUrl/")
                .build()
            
            try {
                val response = client?.newCall(request)?.execute()
                val success = response?.isSuccessful == true
                val responseCode = response?.code
                val responseBody = response?.body?.string()
                response?.close()
                
                // Log for debugging
                println("HTTP Response Code: $responseCode")
                println("HTTP Response Body: $responseBody")
                
                isConnected = success
                return success
            } catch (e: Exception) {
                println("HTTP Connection Error: ${e.message}")
                e.printStackTrace()
                isConnected = false
                return false
            }
            
        } catch (e: Exception) {
            isConnected = false
            return false
        }
    }
    
    fun disconnect() {
        isConnected = false
        client?.dispatcher?.executorService?.shutdown()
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
            val requestBody = RequestBody.create(null, json)
            
            val request = Request.Builder()
                .url("$baseUrl/")
                .post(requestBody)
                .build()
            
            // Send asynchronously to avoid blocking
            client?.newCall(request)?.enqueue(object : Callback {
                override fun onFailure(call: Call, e: IOException) {
                    // Handle error silently for now
                }
                
                override fun onResponse(call: Call, response: Response) {
                    response.close()
                }
            })
            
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
