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
current_frame = None
while True:

    packet, addr = client_socket.recvfrom(2048)
    # recived_packets.append(packet) not needed not for logs
    frame_id, chunk_idx, total_chunks, data = Frame.give_headers(packet)
    # print('frame_id:', frame_id, "chunk_idx:", chunk_idx, "total_chunks:", total_chunks)
    if current_frame is None or frame_id != current_frame.frame_id:  # None - for first illustration
        current_frame = Frame(frame_id=frame_id, total_chunks=total_chunks)

    current_frame.add_chunk(chunk_idx, data)
    if len(current_frame.chunks) == current_frame.total_chunks:
        image = current_frame.make_frame()
        if current_frame is not None:
            cv.imshow("Video", image)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break
