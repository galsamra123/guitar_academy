import time

import cv2 as cv

from Frame import Frame

# CAMERA_NUM = 0
IP = '127.0.0.1'
PORT = 6767
FPS = 30
FRAME_TIME = 1.0 / FPS


# q for closing


class Camera:
    def __init__(self, sock, camera_num, want_to_show, target_address=(IP, PORT)):
        self.cap = None
        self.camera_num = camera_num
        self.id_counter = 0
        self.socket_to_sendto = sock
        self.target_address = target_address
        self.alive = True
        self.want_to_show = want_to_show

    def start(self):
        self.cap = cv.VideoCapture(self.camera_num)
        if not self.cap.isOpened():
            print("Cannot open camera")
            exit()
        while True:
            loop_start = time.perf_counter()
            # Capture frame-by-frame
            ret, frame = self.cap.read()

            # if frame is read correctly ret is True
            if not ret:
                print("Can't receive frame (stream end?). Exiting ...")
                break
            # Our operations on the frame come here
            # Display the resulting frame on screen
            if self.want_to_show:
                cv.imshow('frame', frame)
            # make udp
            self.id_counter += 1
            encode = [int(cv.IMWRITE_JPEG_QUALITY), 80]  # all this just decide quality
            success, encoded_img = cv.imencode('.jpg', frame, encode)  # makes .jpg into ram
            # encoded image - 1D NumPy array holding the compressed JPEG data
            if success:
                jpeg = encoded_img.tobytes()  # turn to byts
                self.up_and_away(jpeg)
            elapsed = time.perf_counter() - loop_start
            sleep_time = FRAME_TIME - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)
            if cv.waitKey(1) == ord('q'):
                self.alive = False
                break

        # When everything done, release the capture
        self.cap.release()
        cv.destroyAllWindows()

    def up_and_away(self, jpeg):
        frame_id = self.id_counter
        this_frame = Frame(frame_data=jpeg, frame_id=frame_id)
        this_frame_packets = this_frame.make_packets()
        for packet in this_frame_packets:
            self.socket_to_sendto.sendto(packet, self.target_address)
