# Smart Attendance System

A face recognition-based attendance management system built with Python, OpenCV, and Flask. This project automates the attendance marking process using facial recognition technology.

## Features

- **Face Recognition**: Uses OpenCV's LBPH (Local Binary Patterns Histograms) algorithm for accurate face recognition
- **Web Dashboard**: Flask-based web interface for managing students and viewing attendance records
- **Database Storage**: SQLite database for storing student information and attendance records
- **Real-time Processing**: Live camera feed for face detection and attendance marking
- **Daily Reports**: Automated email reports for attendance records

## Project Structure

```
smart-attendance/
├── flask_app/              # Web application
│   ├── app.py             # Main Flask application
│   └── templates/         # HTML templates
│       └── index.html     # Dashboard interface
├── scripts/               # Python scripts
│   ├── capture_dataset.py # Face capture for training
│   ├── train_model.py     # Model training
│   ├── recognize_and_mark.py # Face recognition & attendance
│   ├── db_helper.py       # Database operations
│   └── send_daily_report.py # Email reports
├── dataset/               # Training images (auto-created)
├── models/                # Trained models and label maps
├── db/                    # SQLite database
│   └── attendance.db
├── haarcascades/          # OpenCV face detection models
│   └── haarcascade_frontalface_default.xml
└── README.md
```

## Installation

### Prerequisites

- Python 3.6+
- OpenCV
- Flask
- NumPy
- SQLite3

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/senthil-prabhu-sudo/smart-attendance.git
   cd smart-attendance
   ```

2. **Install required packages:**
   ```bash
   pip install opencv-python flask numpy
   ```

3. **Run the application:**
   ```bash
   cd flask_app
   python app.py
   ```

4. **Access the dashboard:**
   Open your browser and navigate to `http://localhost:5000`

## Usage

### 1. Adding Students

1. Open the web dashboard
2. Click "Add Student"
3. Enter student name and roll number
4. The system will automatically start capturing 50 face images for training

### 2. Training the Model

1. After adding students, click "Train Model"
2. The system will train the LBPH face recognizer using captured images
3. Models are saved in the `models/` directory

### 3. Marking Attendance

1. Click "Mark Attendance" on the dashboard
2. The camera will open and detect faces in real-time
3. Recognized students will have their attendance marked automatically
4. Attendance is recorded with timestamp and date

### 4. Viewing Attendance

- The dashboard displays today's attendance records
- Each record shows student name, roll number, and time
- Data is stored in the SQLite database

## Technical Details

### Face Recognition Process

1. **Face Detection**: Uses Haar Cascade classifier for face detection
2. **Feature Extraction**: LBPH algorithm extracts facial features
3. **Recognition**: Compares features against trained model
4. **Threshold**: Confidence threshold of 70 for recognition

### Database Schema

**Students Table:**
- `id`: Primary key
- `name`: Student name
- `roll`: Roll number

**Attendance Table:**
- `id`: Primary key
- `student_id`: Foreign key to students
- `name`: Student name
- `roll`: Roll number
- `date`: Date of attendance
- `time`: Time of attendance

### File Organization

- **Training Images**: Stored in `dataset/{student_name}/` with format `{name}_{number}.jpg`
- **Models**: LBPH model saved as `lbph_model.yml`
- **Labels**: JSON mapping of student names to model labels
- **Database**: SQLite file at `db/attendance.db`

## Configuration

### Email Reports

To enable daily email reports:

1. Edit `scripts/send_daily_report.py`
2. Configure SMTP settings:
   ```python
   smtp_host = "smtp.gmail.com"
   smtp_port = 587
   sender = "your_email@gmail.com"
   password = "your_app_password"
   recipients = ["teacher@example.com"]
   ```

3. Run the script manually or set up a cron job for automated reports

### Camera Settings

The system uses the default camera (index 0). To use a different camera:

1. Edit the camera initialization in relevant scripts:
   ```python
   cap = cv2.VideoCapture(1)  # Use camera index 1
   ```

## Troubleshooting

### Common Issues

1. **Camera not found**: Ensure camera is connected and accessible
2. **Poor recognition**: Ensure good lighting and clear face visibility
3. **Model not found**: Train the model after adding students
4. **Database errors**: Check file permissions for the `db/` directory

### Performance Tips

- Ensure adequate lighting for better face detection
- Use high-quality camera for accurate recognition
- Regularly retrain the model with new images if needed
- Keep the dataset organized and remove unused images

## Security Considerations

- Store email passwords securely (use app passwords for Gmail)
- Consider HTTPS for production deployment
- Implement user authentication for the web interface
- Regularly backup the database

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For issues and questions:
- Create a GitHub issue
- Check the troubleshooting section
- Review the code comments for implementation details

## Future Enhancements

- [ ] Mobile application interface
- [ ] Multiple camera support
- [ ] Advanced face recognition algorithms (Deep Learning)
- [ ] User authentication system
- [ ] Attendance analytics and visualization
- [ ] Integration with existing school management systems