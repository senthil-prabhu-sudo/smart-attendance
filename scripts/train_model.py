# scripts/train_model.py
import cv2
import numpy as np
from pathlib import Path

DATASET_DIR = Path(__file__).resolve().parent.parent / "dataset"
MODEL_PATH = Path(__file__).resolve().parent.parent / "models"
MODEL_PATH.mkdir(parents=True, exist_ok=True)
HAAR_PATH = Path(__file__).resolve().parent.parent / "haarcascades" / "haarcascade_frontalface_default.xml"

def prepare_training_data():
    faces = []
    labels = []
    label_map = {}   # name -> int
    current_label = 0
    face_cascade = cv2.CascadeClassifier(str(HAAR_PATH))
    for person_dir in DATASET_DIR.iterdir():
        if not person_dir.is_dir():
            continue
        name = person_dir.name
        if name not in label_map:
            label_map[name] = current_label
            current_label += 1
        label = label_map[name]
        for img_path in person_dir.glob("*.jpg"):
            img = cv2.imread(str(img_path))
            if img is None:
                continue
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces_rects = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)
            # If face not detected, use whole image (as fallback)
            if len(faces_rects) == 0:
                faces.append(gray)
                labels.append(label)
            else:
                for (x,y,w,h) in faces_rects:
                    face_roi = gray[y:y+h, x:x+w]
                    face_resized = cv2.resize(face_roi, (200,200))
                    faces.append(face_resized)
                    labels.append(label)
    return faces, labels, label_map

def train_and_save():
    faces, labels, label_map = prepare_training_data()
    if len(faces) == 0:
        print("No training data found. Capture dataset first.")
        return
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    print("[INFO] Training on", len(faces), "images for", len(label_map), "people")
    recognizer.train(faces, np.array(labels))
    recognizer.write(str(MODEL_PATH / "lbph_model.yml"))
    # Save label map
    import json
    with open(MODEL_PATH / "label_map.json", "w") as f:
        json.dump(label_map, f)
    print("[INFO] Model and labels saved to models/")

if __name__ == "__main__":
    train_and_save()
