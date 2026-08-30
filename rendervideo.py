import cv2
from renderengine import renderer
from getkeys import get_key,get_key2
def PlayVideo(video :str):
    cap = cv2.VideoCapture(f"videos/{video}")

    renderer_ = renderer()
    paused = False
    while True:
        
        
        if   paused == False:
            ret, frame = cap.read()   # frame is a numpy array in BGR order
            if not ret:
                break   # no more frames (end of video)
            
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            renderer_.PlayFrame(frame_rgb)

        key = get_key2()
        if key == ' ':
            paused = not paused

            if paused:
                print("Playback Paused.")
                print("Press Q to quit")
            else:
                print("Playback Resumed.")
        elif key == "q":
            break
            
     

    cap.release()