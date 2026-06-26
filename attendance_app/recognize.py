import cv2
import face_recognition
import numpy as np
import os
import csv
from datetime import date, datetime

KNOWN_DIR = os.path.join(os.path.dirname(__file__), "data", "known")
ATTENDANCE_DIR = os.path.join(os.path.dirname(__file__), "data", "attendance")

def load_known_faces():
    known_encodings, known_names = [], []
    for file in os.listdir(KNOWN_DIR):
        if file.endswith(".npy"):
            known_encodings.append(np.load(os.path.join(KNOWN_DIR, file)))
            known_names.append(os.path.splitext(file)[0])
    return known_encodings, known_names

def mark_attendance(name: str):
    today = str(date.today())
    csv_path = os.path.join(ATTENDANCE_DIR, f"{today}.csv")
    already_marked = set()

    if os.path.exists(csv_path):
        with open(csv_path, "r") as f:
            for row in csv.reader(f):
                if row:
                    already_marked.add(row[0])

    if name not in already_marked:
        with open(csv_path, "a", newline="") as f:
            csv.writer(f).writerow([name, datetime.now().strftime("%H:%M:%S")])
        print(f"[INFO] Attendance marked for '{name}'")
    else:
        print(f"[INFO] '{name}' already marked today.")

def run_recognition():
    known_encodings, known_names = load_known_faces()
    if not known_encodings:
        return "No registered faces found. Please register first."

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        return "Cannot access webcam."

    print("[INFO] Starting recognition. Press 'q' to quit.")
    marked = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        small = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

        locations = face_recognition.face_locations(rgb_small)
        encodings = face_recognition.face_encodings(rgb_small, locations)

        for encoding, location in zip(encodings, locations):
            distances = face_recognition.face_distance(known_encodings, encoding)
            best = np.argmin(distances)
            matches = face_recognition.compare_faces(known_encodings, encoding)
            name = known_names[best] if matches[best] else "Unknown"

            if name != "Unknown" and name not in marked:
                mark_attendance(name)
                marked.append(name)

            top, right, bottom, left = [v * 4 for v in location]
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, name, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.imshow("Attendance - Press 'q' to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return "Detected: " + ", ".join(marked) if marked else "No known faces detected."
