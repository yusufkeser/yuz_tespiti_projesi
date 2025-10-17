import cv2
import os

CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"

class FaceDetector:
    def __init__(self, scaleFactor=1.3, minNeighbors=5, save_faces=False, save_dir="../screenshots"):
        self.face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
        self.scaleFactor = scaleFactor
        self.minNeighbors = minNeighbors
        self.save_faces = save_faces
        self.save_dir = save_dir
        if save_faces:
            os.makedirs(save_dir, exist_ok=True)

    def detect(self, gray_frame):
        faces = self.face_cascade.detectMultiScale(gray_frame,
                                                    scaleFactor=self.scaleFactor,
                                                    minNeighbors=self.minNeighbors)
        return faces

    def draw_boxes(self, frame, faces):
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, "Yuz Tespit Edildi", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        return frame

    def save_faces_from_frame(self, frame, faces):
        count = 0
        for (x, y, w, h) in faces:
            face_img = frame[y:y+h, x:x+w]
            path = os.path.join(self.save_dir, f"yuz_{count}.jpg")
            cv2.imwrite(path, face_img)
            count += 1
        return count
