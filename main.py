import cv2
from face_detector import FaceDetector
from utils import check_camera, log

def main():
    if not check_camera(0):
        print("Kamera bulunamadı.")
        return

    detector = FaceDetector(scaleFactor=1.3, minNeighbors=5, save_faces=False)
    cap = cv2.VideoCapture(0)
    print("Kamera başlatıldı — çıkmak için 'q' tuşuna bas.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Görüntü alınamıyor.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector.detect(gray)

        cv2.putText(frame, f"Yuz sayisi: {len(faces)}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

        frame = detector.draw_boxes(frame, faces)


        cv2.imshow("Yuz Tespit Uygulamasi", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Çıkış yapılıyor...")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
