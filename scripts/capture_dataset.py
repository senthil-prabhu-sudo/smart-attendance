# scripts/capture_dataset.py
import cv2
import os
from pathlib import Path
from scripts.db_helper import add_student, init_db

HAAR_PATH = Path(__file__).resolve().parent.parent / "haarcascades" / "haarcascade_frontalface_default.xml"
DATASET_DIR = Path(__file__).resolve().parent.parent / "dataset"

def capture_for_name(name, num_images=50, delay=0.1):
    name_dir = DATASET_DIR / name
    name_dir.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(0)
    face_cascade = cv2.CascadeClassifier(str(HAAR_PATH))
    count = len(list(name_dir.glob("*.jpg")))  # continue if exists
    print(f"[INFO] Starting capture for '{name}' — saving in {name_dir}")
    while count < num_images:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
        for (x,y,w,h) in faces:
            face_img = frame[y:y+h, x:x+w]
            count += 1
            file_path = name_dir / f"{name}_{count}.jpg"
            cv2.imwrite(str(file_path), face_img)
            cv2.rectangle(frame, (x,y),(x+w,y+h),(0,255,0),2)
            cv2.putText(frame, f"Captured {count}/{num_images}", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0),2)
        cv2.imshow("Capture - press q to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
    # Ensure student saved in DB
    init_db()
    add_student(name)
    print(f"[INFO] Finished capture for {name}. Images saved: {count}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True, help="Student name (no spaces recommended)")
    parser.add_argument("--num", type=int, default=50, help="Number of images to capture")
    args = parser.parse_args()
    capture_for_name(args.name, args.num)
