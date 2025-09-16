import cv2
import socket
import numpy as np
import time

# Server details
SERVER_IP = "127.0.0.1"   # Change to your server IP
SERVER_PORT = 9999
ADDR = (SERVER_IP, SERVER_PORT)

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Open video file
cap = cv2.VideoCapture("sample.mp4")  # Change to your video file path
fps = cap.get(cv2.CAP_PROP_FPS)
if fps == 0:
    fps = 25  # default if FPS not detected
frame_interval = 1.0 / fps

print("Server started, streaming video...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("Video transmission ended.")
        break

    # Resize frame for faster transmission
    frame = cv2.resize(frame, (400, 300))

    # Encode frame to JPEG
    encoded, buffer = cv2.imencode(".jpg", frame)
    data = buffer.tobytes()

    # Split data into chunks (max 65000 bytes)
    size = 60000
    for i in range(0, len(data), size):
        chunk = data[i:i+size]
        # Add marker: 1 if last packet else 0
        marker = 1 if (i+size) >= len(data) else 0
        sock.sendto(marker.to_bytes(1, 'big') + chunk, ADDR)

    time.sleep(frame_interval)  # maintain FPS

cap.release()
sock.close()
