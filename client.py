import socket
from Camera import *
IP = '127.0.0.1'
SERVER_IP = '127.0.0.1'
UDP_PORT = 6767
TCP_PORT = 5000
HEADER_SIZE = 8

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2 * 1024 * 1024)
client_socket.bind((IP, PORT))
recived_packets = []

tcp_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
tcp_client.connect((SERVER_IP, TCP_PORT))
tcp_client.send(b"START")
tcp_client.close()

chunks = {}
frames = {}
last_displayed_frame = 0
current_frame = None
while True:

    packet, addr = client_socket.recvfrom(2048)
    # recived_packets.append(packet) not needed not for logs
    frame_id, chunk_idx, total_chunks, data = Frame.give_headers(packet)
    if frame_id <= last_displayed_frame:
        continue
    if frame_id not in frames:
        frames[frame_id] = Frame(frame_id=frame_id, total_chunks=total_chunks)
        if cv.waitKey(1) & 0xFF == ord('q'):
            break
    # print('frame_id:', frame_id, "chunk_idx:", chunk_idx, "total_chunks:", total_chunks)
    frames[frame_id].add_chunk(chunk_idx, data)
    if len(frames[frame_id].chunks) == frames[frame_id].total_chunks:
        image = frames[frame_id].make_frame()
        if image is not None:
            cv.imshow("Video", image)
            last_displayed_frame = frame_id
        for old in list(frames.keys()):
            if old <= last_displayed_frame:
                del frames[old]
