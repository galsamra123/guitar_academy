import socket
from Camera import *

CLIENT_IP = '127.0.0.1'
UDP_PORT = 6767
TCP_PORT = 5000

tcp_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
tcp_server.bind((IP, TCP_PORT))
tcp_server.listen(1)
print("Waiting for client to connect over TCP...")

conn, client_addr = tcp_server.accept()
print(f"Client connected from {client_addr}")

# 2. Wait for the "START" command before starting the Camera
msg = conn.recv(1024).decode()
if msg == "START":
    print("Received START! Launching UDP stream...")
    server_udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    streamer = Camera(sock=server_udp_sock, camera_num=r"C:\Users\Lenovo\Downloads\Hydrolic Press 5 Minute Countdown.mp4"
                      , want_to_show=False)
    streamer.start()
