import cv2
from renderengine import renderer

cap = cv2.VideoCapture("videos/video3.mp4")

renderer_ = renderer()

while True:
    ret, frame = cap.read()   # frame is a numpy array in BGR order
    if not ret:
        break   # no more frames (end of video)

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    renderer_.PlayFrame(frame_rgb)
    # frame_rgb is now a numpy array you can pass straight into your renderer:
    # renderer_instance.PlayFrame(frame_rgb)

cap.release()