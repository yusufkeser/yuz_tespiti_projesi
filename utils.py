import cv2

def check_camera(index=0):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        cap.release()
        return False
    cap.release()
    return True

def log(s):
    print(f"[LOG] {s}")
