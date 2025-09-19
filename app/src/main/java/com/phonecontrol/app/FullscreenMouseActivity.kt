package com.phonecontrol.app

import android.os.Bundle
import android.os.Vibrator
import android.view.MotionEvent
import android.view.View
import android.view.WindowManager
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.phonecontrol.app.databinding.ActivityFullscreenMouseBinding
import com.phonecontrol.app.network.SimpleControlClient

class FullscreenMouseActivity : AppCompatActivity() {
    
    private lateinit var binding: ActivityFullscreenMouseBinding
    private lateinit var controlClient: SimpleControlClient
    private lateinit var vibrator: Vibrator
    
    private var lastTouchX = 0f
    private var lastTouchY = 0f
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        // Make full screen
        window.setFlags(
            WindowManager.LayoutParams.FLAG_FULLSCREEN,
            WindowManager.LayoutParams.FLAG_FULLSCREEN
        )
        
        binding = ActivityFullscreenMouseBinding.inflate(layoutInflater)
        setContentView(binding.root)
        
        vibrator = ContextCompat.getSystemService(this, Vibrator::class.java)!!
        controlClient = SimpleControlClient()
        
        // Get connection info from intent
        val ipAddress = intent.getStringExtra("ipAddress") ?: "192.168.1.35"
        val port = intent.getIntExtra("port", 8888)
        
        // Connect to server
        val connected = controlClient.connect(ipAddress, port)
        if (!connected) {
            // Show error and exit
            android.widget.Toast.makeText(this, "Failed to connect to server", android.widget.Toast.LENGTH_SHORT).show()
            finish()
        }
        
        setupUI()
        setupClickListeners()
    }
    
    private fun setupUI() {
        // Hide system UI for true full screen
        window.decorView.systemUiVisibility = (
            View.SYSTEM_UI_FLAG_FULLSCREEN
            or View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            or View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
        )
        
        // Make sure the mouse pad is clickable
        binding.fullscreenMousePad.isClickable = true
        binding.fullscreenMousePad.isFocusable = true
    }
    
    private fun setupClickListeners() {
        // Mouse pad touch handling
        binding.fullscreenMousePad.setOnTouchListener { _, event ->
            when (event.action) {
                MotionEvent.ACTION_DOWN -> {
                    lastTouchX = event.x
                    lastTouchY = event.y
                    vibrate()
                }
                MotionEvent.ACTION_MOVE -> {
                    val deltaX = event.x - lastTouchX
                    val deltaY = event.y - lastTouchY
                    
                    if (Math.abs(deltaX) > 2 || Math.abs(deltaY) > 2) {
                        sendMouseMove(deltaX.toInt(), deltaY.toInt())
                        lastTouchX = event.x
                        lastTouchY = event.y
                    }
                }
                MotionEvent.ACTION_UP -> {
                    // Only click if it was a tap (not a drag)
                    val deltaX = event.x - lastTouchX
                    val deltaY = event.y - lastTouchY
                    if (Math.abs(deltaX) < 10 && Math.abs(deltaY) < 10) {
                        sendMouseClick("left")
                        vibrate()
                    }
                }
            }
            true
        }
        
        // Control buttons
        binding.btnFullscreenLeftClick.setOnClickListener { 
            sendMouseClick("left")
            vibrate()
        }
        
        binding.btnFullscreenRightClick.setOnClickListener { 
            sendMouseClick("right")
            vibrate()
        }
        
        binding.btnFullscreenScrollUp.setOnClickListener { 
            sendMouseScroll(1)
            vibrate()
        }
        
        binding.btnFullscreenScrollDown.setOnClickListener { 
            sendMouseScroll(-1)
            vibrate()
        }
        
        binding.btnExitFullscreen.setOnClickListener {
            finish()
        }
        
        // Make sure buttons are clickable
        binding.btnFullscreenLeftClick.isClickable = true
        binding.btnFullscreenRightClick.isClickable = true
        binding.btnFullscreenScrollUp.isClickable = true
        binding.btnFullscreenScrollDown.isClickable = true
        binding.btnExitFullscreen.isClickable = true
    }
    
    private fun sendMouseMove(deltaX: Int, deltaY: Int) {
        controlClient.sendMouseMove(deltaX, deltaY)
    }
    
    private fun sendMouseClick(button: String) {
        controlClient.sendMouseClick(button)
    }
    
    private fun sendMouseScroll(direction: Int) {
        controlClient.sendMouseScroll(direction)
    }
    
    private fun vibrate() {
        vibrator.vibrate(50)
    }
    
    override fun onDestroy() {
        super.onDestroy()
        controlClient.disconnect()
    }
}
