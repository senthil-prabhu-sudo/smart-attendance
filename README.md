# Smart Attendance System using Face Recognition 🎓

### Tech Stack
- Python, OpenCV, NumPy, Flask, SQLite
- Face Recognition using LBPH Algorithm

### Features
- Automatic attendance marking via webcam
- Stores data in database or CSV
- Optional Flask dashboard for report viewing

### Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m scripts.capture_dataset --name YourName --num 50
python -m scripts.train_model
python -m scripts.recognize_and_mark
