# scripts/recognize_and_mark.py
import cv2
import numpy as np
from pathlib import Path
import time
import json
from scripts.db_helper import mark_attendance, init_db

HAAR_PATH = Path(__file__).resolve().parent.parent / "haarcascades" / "haarcascade_frontalface_default.xml"
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "lbph_model.yml"
LABEL_MAP_PATH = Path(__file__).resolve().parent.parent / "models" / "label_map.json"

def load_recognizer():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Model not found. Train the model first.")
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(str(MODEL_PATH))
    with open(LABEL_MAP_PATH, "r") as f:
        label_map = json.load(f)
    # invert label_map to map int->name
    inv_label_map = {int(v): k for k, v in label_map.items()}
    return recognizer, inv_label_map

def main(threshold=70):
    init_db()  # ensure db exists
    face_cascade = cv2.CascadeClassifier(str(HAAR_PATH))
    recognizer, inv_label_map = load_recognizer()
    cap = cv2.VideoCapture(0)
    last_marked = {}  # name -> timestamp, avoid repeated marking in same run
    cooldown_seconds = 10  # don't re-mark same person within this many seconds
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
        for (x,y,w,h) in faces:
            face_roi = gray[y:y+h, x:x+w]
            face_resized = cv2.resize(face_roi, (200,200))
            label, conf = recognizer.predict(face_resized)
            name = inv_label_map.get(label, "Unknown")
            if conf < threshold:
                # recognized
                now = time.time()
                last_time = last_marked.get(name, 0)
                if now - last_time > cooldown_seconds:
                    marked = mark_attendance(name)
                    if marked:
                        print(f"[ATTENDANCE] Marked {name}")
                    else:
                        print(f"[ATTENDANCE] {name} already marked today")
                    last_marked[name] = now
                label_text = f"{name} ({conf:.1f})"
                color = (0,255,0)
            else:
                label_text = f"Unknown ({conf:.1f})"
                color = (0,0,255)
            cv2.rectangle(frame, (x,y), (x+w, y+h), color, 2)
            cv2.putText(frame, label_text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        cv2.imshow("Attendance - press q to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
