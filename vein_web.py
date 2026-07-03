import cv2
import numpy as np
import subprocess
import time
from flask import Flask, Response

# --- CONFIGURATION ---
CAMERA_CMD = [
    "rpicam-vid", "-t", "0", 
    "--inline", 
    "--width", "640", "--height", "480", 
    "--codec", "mjpeg", 
    "--listen", "-o", "tcp://0.0.0.0:8888"
]

app = Flask(__name__)

# 1. Start the Camera Driver in the Background
print("Starting Camera Driver...")
camera_process = subprocess.Popen(CAMERA_CMD)
time.sleep(2) # Give it 2 seconds to warm up

# 2. Connect OpenCV to the stream
cap = cv2.VideoCapture("tcp://127.0.0.1:8888")
clahe = cv2.createCLAHE(clipLimit=5.0, tileGridSize=(8, 8))

def generate_frames():
    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        # --- VEIN PROCESSING ---
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # Grayscale
        enhanced = clahe.apply(gray)                   # Enhance Contrast
        final_view = cv2.bitwise_not(enhanced)         # Invert (White Veins)
        
        # Encode the frame as a JPEG image to send to browser
        ret, buffer = cv2.imencode('.jpg', final_view)
        frame_bytes = buffer.tobytes()

        # Stream it as a "Multipart" message (Standard video stream format)
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    # Simple message to confirm it's working
    return "<h1>Vein Detector Live</h1><img src='/video_feed' width='640'>"

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    try:
        # Run the website on Port 5000
        app.run(host='0.0.0.0', port=5000, debug=False)
    finally:
        # Cleanup: Kill the camera process when we stop
        camera_process.kill()
        cap.release()