package com.phonecontrol.app

import android.os.Bundle
import android.os.Vibrator
import android.view.MotionEvent
import android.view.View
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.google.android.material.button.MaterialButton
import com.google.android.material.textfield.TextInputEditText
import com.google.android.material.textview.MaterialTextView
import com.phonecontrol.app.databinding.ActivityMainBinding
import com.phonecontrol.app.network.SimpleControlClient
import com.phonecontrol.app.network.ControlClientManager
import com.phonecontrol.app.utils.InputValidator
import kotlinx.coroutines.*
import android.content.Intent

class MainActivity : AppCompatActivity() {
    
    private lateinit var binding: ActivityMainBinding
    private lateinit var controlClient: SimpleControlClient
    private lateinit var vibrator: Vibrator
    
    private var isConnected = false
    private var lastTouchX = 0f
    private var lastTouchY = 0f
    
    private val coroutineScope = CoroutineScope(Dispatchers.Main + SupervisorJob())
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)
        
        vibrator = ContextCompat.getSystemService(this, Vibrator::class.java)!!
        controlClient = ControlClientManager.getInstance()
        
        setupUI()
        setupClickListeners()
    }
    
    private fun setupUI() {
        // Set default values
        binding.etIpAddress.setText("192.168.1.100")
        binding.etPort.setText("8888")
        updateConnectionStatus(false)
    }
    
    private fun setupClickListeners() {
        // Connection button
        binding.btnConnect.setOnClickListener {
            if (isConnected) {
                disconnect()
            } else {
                connect()
            }
        }
        
        // Mouse controls
        setupMousePad()
        binding.btnLeftClick.setOnClickListener { sendMouseClick("left") }
        binding.btnRightClick.setOnClickListener { sendMouseClick("right") }
        binding.btnScrollUp.setOnClickListener { sendMouseScroll(1) }
        binding.btnScrollDown.setOnClickListener { sendMouseScroll(-1) }
        binding.btnMaximizeMouse.setOnClickListener { openFullscreenMouse() }
        
        // Keyboard controls
        binding.btnSendText.setOnClickListener { sendText() }
        binding.btnEnter.setOnClickListener { sendKey("enter") }
        binding.btnSpace.setOnClickListener { sendKey("space") }
        binding.btnBackspace.setOnClickListener { sendKey("backspace") }
        binding.btnTab.setOnClickListener { sendKey("tab") }
        binding.btnEscape.setOnClickListener { sendKey("escape") }
    }
    
    private fun setupMousePad() {
        binding.mousePad.setOnTouchListener { _, event ->
            when (event.action) {
                MotionEvent.ACTION_DOWN -> {
                    lastTouchX = event.x
                    lastTouchY = event.y
                    vibrate()
                }
                MotionEvent.ACTION_MOVE -> {
                    val deltaX = event.x - lastTouchX
                    val deltaY = event.y - lastTouchY
                    
                    // Reduce sensitivity for better control
                    val sensitivity = 0.5f
                    val scaledDeltaX = (deltaX * sensitivity).toInt()
                    val scaledDeltaY = (deltaY * sensitivity).toInt()
                    
                    if (Math.abs(scaledDeltaX) > 1 || Math.abs(scaledDeltaY) > 1) {
                        sendMouseMove(scaledDeltaX, scaledDeltaY)
                        lastTouchX = event.x
                        lastTouchY = event.y
                    }
                }
            }
            true
        }
    }
    
    private fun connect() {
        val ipAddress = binding.etIpAddress.text.toString().trim()
        val port = binding.etPort.text.toString().trim()
        
        if (!InputValidator.isValidIpAddress(ipAddress)) {
            showToast("Invalid IP Address")
            return
        }
        
        if (!InputValidator.isValidPort(port)) {
            showToast("Invalid Port")
            return
        }
        
        binding.btnConnect.isEnabled = false
        binding.btnConnect.text = "Connecting..."
        
        coroutineScope.launch {
            try {
                showToast("Attempting to connect to $ipAddress:$port...")
                
                // Run connection in IO thread
                val success = withContext(Dispatchers.IO) {
                    try {
                        ControlClientManager.connect(ipAddress, port.toInt())
                    } catch (e: Exception) {
                        withContext(Dispatchers.Main) {
                            showToast("Connection error: ${e.message}")
                        }
                        false
                    }
                }
                
                // Update UI in main thread
                withContext(Dispatchers.Main) {
                    if (success) {
                        isConnected = true
                        updateConnectionStatus(true)
                        showToast("Connected successfully!")
                        binding.btnConnect.text = "Disconnect"
                    } else {
                        isConnected = false
                        updateConnectionStatus(false)
                        showToast("Connection failed! Check IP and port.")
                        binding.btnConnect.text = "Connect"
                    }
                    binding.btnConnect.isEnabled = true
                }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) {
                    showToast("Connection error: ${e.message}")
                    binding.btnConnect.isEnabled = true
                    binding.btnConnect.text = "Connect"
                }
            }
        }
    }
    
    private fun disconnect() {
        coroutineScope.launch {
            withContext(Dispatchers.IO) {
                ControlClientManager.disconnect()
            }
            isConnected = false
            updateConnectionStatus(false)
            showToast("Disconnected")
        }
    }
    
    private fun sendMouseMove(deltaX: Int, deltaY: Int) {
        if (!isConnected) return
        
        coroutineScope.launch {
            withContext(Dispatchers.IO) {
                controlClient.sendMouseMove(deltaX, deltaY)
            }
        }
    }
    
    private fun sendMouseClick(button: String) {
        if (!isConnected) return
        
        vibrate()
        coroutineScope.launch {
            withContext(Dispatchers.IO) {
                controlClient.sendMouseClick(button)
            }
        }
    }
    
    private fun sendMouseScroll(direction: Int) {
        if (!isConnected) return
        
        vibrate()
        coroutineScope.launch {
            withContext(Dispatchers.IO) {
                controlClient.sendMouseScroll(direction)
            }
        }
    }
    
    private fun sendText() {
        if (!isConnected) return
        
        val text = binding.etTextInput.text.toString()
        if (text.isNotEmpty()) {
            coroutineScope.launch {
                withContext(Dispatchers.IO) {
                    controlClient.sendText(text)
                }
            }
            binding.etTextInput.text?.clear()
        }
    }
    
    private fun sendKey(key: String) {
        if (!isConnected) return
        
        vibrate()
        coroutineScope.launch {
            withContext(Dispatchers.IO) {
                controlClient.sendKey(key)
            }
        }
    }
    
    private fun updateConnectionStatus(connected: Boolean) {
        binding.tvConnectionStatus.text = if (connected) "Connected" else "Disconnected"
        binding.tvConnectionStatus.setTextColor(
            ContextCompat.getColor(
                this,
                if (connected) R.color.teal_700 else R.color.gray_800
            )
        )
    }
    
    private fun vibrate() {
        vibrator.vibrate(50)
    }
    
    private fun openFullscreenMouse() {
        if (!isConnected) {
            showToast("Please connect first!")
            return
        }
        
        val intent = Intent(this, SimpleFullscreenMouseActivity::class.java)
        intent.putExtra("ipAddress", binding.etIpAddress.text.toString().trim())
        intent.putExtra("port", binding.etPort.text.toString().trim().toIntOrNull() ?: 8888)
        intent.putExtra("isConnected", true)
        startActivity(intent)
    }
    
    private fun showToast(message: String) {
        Toast.makeText(this, message, Toast.LENGTH_SHORT).show()
    }
    
    override fun onDestroy() {
        super.onDestroy()
        coroutineScope.cancel()
        if (isConnected) {
            controlClient.disconnect()
        }
    }
}



