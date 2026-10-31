from concurrent.futures import ThreadPoolExecutor
import cv2
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def face_tracker_worker():

    cap = cv2.VideoCapture(0)
   
    while True:
        ret, frame = cap.read()
        frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(frame_gray, scaleFactor=1.1, minNeighbors=5)
        
        for x, y, w, h in faces:
            center = (x + w // 2, y + h //2)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv2.imshow("frame", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'): 
            break
    cap.release()
    cv2.destroyAllWindows()

def face_tracker_plotter_worker():
    while True:
        # Placeholder for plotting logic
        pass

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=2) as executor:
        executor.submit(face_tracker_worker)
        executor.submit(face_tracker_plotter_worker)  # Assuming face_tracker_plotter_worker is defined elsewhere