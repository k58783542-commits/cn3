import cv2
import socket
import numpy as np

# Client details
CLIENT_IP = "0.0.0.0"   # Listen on all interfaces
CLIENT_PORT = 9999
ADDR = (CLIENT_IP, CLIENT_PORT)

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(ADDR)

print("Client started, waiting for video stream...")

data_buffer = b""

while True:
    packet, _ = sock.recvfrom(65536)

    marker = packet[0]  # first byte = marker
    chunk = packet[1:]
    data_buffer += chunk

    if marker == 1:  # last packet of frame
        # Decode frame
        frame_data = np.frombuffer(data_buffer, dtype=np.uint8)
        frame = cv2.imdecode(frame_data, cv2.IMREAD_COLOR)

        if frame is not None:
            cv2.imshow("Video Stream", frame)

        data_buffer = b""  # reset buffer

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

sock.close()
cv2.destroyAllWindows()
