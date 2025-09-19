package com.phonecontrol.app

import android.os.Bundle
import android.os.Vibrator
import android.view.MotionEvent
import android.view.View
import android.view.WindowManager
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.phonecontrol.app.network.SimpleControlClient
import com.phonecontrol.app.network.ControlClientManager

class SimpleFullscreenMouseActivity : AppCompatActivity() {
    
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
        
        // Create a simple full screen view
        val fullScreenView = View(this)
        fullScreenView.setBackgroundColor(ContextCompat.getColor(this, R.color.black))
        setContentView(fullScreenView)
        
        vibrator = ContextCompat.getSystemService(this, Vibrator::class.java)!!
        controlClient = ControlClientManager.getInstance()
        
        // Check if we're already connected
        if (!ControlClientManager.isConnected()) {
            Toast.makeText(this, "Not connected to server", Toast.LENGTH_SHORT).show()
            finish()
            return
        }
        
        setupTouchHandling(fullScreenView)
    }
    
    private fun setupTouchHandling(view: View) {
        view.setOnTouchListener { _, event ->
            when (event.action) {
                MotionEvent.ACTION_DOWN -> {
                    lastTouchX = event.x
                    lastTouchY = event.y
                    vibrate()
                }
                MotionEvent.ACTION_MOVE -> {
                    val deltaX = event.x - lastTouchX
                    val deltaY = event.y - lastTouchY
                    
                    // Adjust sensitivity for full screen
                    val sensitivity = 0.8f
                    val scaledDeltaX = (deltaX * sensitivity).toInt()
                    val scaledDeltaY = (deltaY * sensitivity).toInt()
                    
                    if (Math.abs(scaledDeltaX) > 1 || Math.abs(scaledDeltaY) > 1) {
                        sendMouseMove(scaledDeltaX, scaledDeltaY)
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
    }
    
    private fun sendMouseMove(deltaX: Int, deltaY: Int) {
        controlClient.sendMouseMove(deltaX, deltaY)
    }
    
    private fun sendMouseClick(button: String) {
        controlClient.sendMouseClick(button)
    }
    
    private fun vibrate() {
        vibrator.vibrate(50)
    }
    
    override fun onBackPressed() {
        super.onBackPressed()
        finish()
    }
    
    override fun onDestroy() {
        super.onDestroy()
        controlClient.disconnect()
    }
}
