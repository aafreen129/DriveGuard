import cv2

def get_frame():
    cap = cv2.VideoCapture(0)

    success, frame = cap.read()

    cap.release()

    if success:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return frame

    return None