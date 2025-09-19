package com.phonecontrol.app.utils

import java.util.regex.Pattern

object InputValidator {
    
    private val IP_PATTERN = Pattern.compile(
        "^(([01]?\\d\\d?|2[0-4]\\d|25[0-5])\\.){3}([01]?\\d\\d?|2[0-4]\\d|25[0-5])$"
    )
    
    fun isValidIpAddress(ip: String): Boolean {
        if (ip.isBlank()) return false
        return IP_PATTERN.matcher(ip).matches()
    }
    
    fun isValidPort(port: String): Boolean {
        if (port.isBlank()) return false
        return try {
            val portNum = port.toInt()
            portNum in 1..65535
        } catch (e: NumberFormatException) {
            false
        }
    }
}



