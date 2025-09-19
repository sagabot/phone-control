package com.phonecontrol.app.network

object ControlClientManager {
    private var instance: SimpleControlClient? = null
    private var isConnected = false
    
    fun getInstance(): SimpleControlClient {
        if (instance == null) {
            instance = SimpleControlClient()
        }
        return instance!!
    }
    
    fun isConnected(): Boolean {
        return isConnected
    }
    
    fun setConnected(connected: Boolean) {
        isConnected = connected
    }
    
    fun connect(ipAddress: String, port: Int): Boolean {
        val client = getInstance()
        val success = client.connect(ipAddress, port)
        isConnected = success
        return success
    }
    
    fun disconnect() {
        instance?.disconnect()
        isConnected = false
    }
}
