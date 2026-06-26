import cv2
import face_recognition
import numpy as np
import os

KNOWN_DIR = os.path.join(os.path.dirname(__file__), "data", "known")

def register_person(name: str):
    cap = cv2.VideoCapture(0)
    print(f"[INFO] Look at the camera to register '{name}'. Press 'c' to capture.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Cannot access webcam.")
            break
        cv2.imshow("Register - Press 'c' to capture", frame)
        if cv2.waitKey(1) & 0xFF == ord('c'):
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            encodings = face_recognition.face_encodings(rgb)
            if not encodings:
                print("[WARN] No face detected. Try again.")
                continue
            path = os.path.join(KNOWN_DIR, f"{name}.npy")
            np.save(path, encodings[0])
            print(f"[INFO] Registered '{name}' -> {path}")
            break

    cap.release()
    cv2.destroyAllWindows()
