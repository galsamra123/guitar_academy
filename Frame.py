import math
import struct
import cv2 as cv
import numpy as np


class Frame:
    def __init__(self, frame_id, frame_data=None, total_chunks=0):  # frame data is the jpeg file
        self.frame_data = frame_data
        self.frame_id = frame_id
        self.total_chunks = total_chunks
        self.chunks = {}

    def make_packets(self):
        packets = []
        num_of_chunks = math.ceil(len(self.frame_data) / 1400)
        for chunk in range(num_of_chunks):
            start = chunk * 1400
            this_chunk = self.frame_data[start:start + 1400]
            header = struct.pack('!IHH', self.frame_id, chunk, num_of_chunks)
            packets.append(header + this_chunk)
        return packets

    def add_chunk(self, chunk_idx, data):
        self.chunks[chunk_idx] = data  # places each chunk in same key to their idx

    def make_frame(self):
        ordered_chunks = []
        for i in range(self.total_chunks):
            ordered_chunks.append(self.chunks[i])
        jpeg_bytes = b''.join(ordered_chunks)
        frame = cv.imdecode(np.frombuffer(jpeg_bytes, dtype=np.uint8), cv.IMREAD_COLOR)
        return frame

    @staticmethod
    def give_headers(packet):
        frame_id, chunk_idx, total_chunks = struct.unpack('!IHH', packet[:8])
        data = packet[8:]
        return frame_id, chunk_idx, total_chunks, data
