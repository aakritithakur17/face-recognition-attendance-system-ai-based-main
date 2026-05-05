# face-recognition-attendance-system
AI based Face Recognition Attendance System is used for attendance of not a single but a group of peoples.
A simple and efficient AI-powered Attendance System that uses Face Recognition to mark attendance in real time.
Built using Python, dlib, face_recognition, OpenCV, Streamlit, and SQLite.

# Features
Register faces and encode them using encode_faces.py
Real-time face detection & recognition using webcam
Auto-marks attendance (only once per day per person)
Stores attendance in SQLite database
Exports attendance to a styled PDF report
User-friendly Streamlit interface (main.py)
Clean folder structure for easy understanding
Lightweight, efficient, and beginner-friendly project

# Project Structure
face_recognition_attendance_system/
│── data/
│   ├── faces/                # Face images folder (one folder per person)
│   ├── encodings.pickle      # Stored face encodings
│   ├── attendance.db         # SQLite database
│   └── attendance_report.pdf # Auto-generated PDF reports
│
│── encode_faces.py           # Generates encodings from face images
│── face_recognition_module.py # Real-time recognition + logging
│── pdf_report.py             # Generates stylish PDF report
│── db.py                      # Database helper functions
│── email_utils.py (optional) # OTP/email alerts
│── utils.py                  # Helper functions
│── main.py                   # Streamlit UI
│── requirements.txt          # All project dependencies
│── .gitignore                # Excludes virtual environment + heavy files
│── README.md                 # Project documentation

# Installation Guide
## Clone the Repository
git clone https://github.com/YourUsername/face-recognition-attendance-system.git
cd face-recognition-attendance-system

# Create Virtual environment
py -3.11 -m venv .venv

# Windows
.venv\Scripts\activate

# Install Dependencies
pip install "dlib file's path whic is in project folder"

pip install -r requirements.txt

# Prepare Training Images
Place images like this :
data/faces/
    ├── John/
    │    ├── john1.jpg
    │    ├── john2.jpg
    ├── Priya/
    │    ├── priya1.jpg
    │    └── priya2.jpg
Each folder name = person’s name.

# Step 1 — Encode Faces
python encode_faces.py

# Step 2 — Run Attendance System
python face_recognition_module.py

# Step 3 — Generate Attendance PDF
python pdf_report.py

# Run Streamlit App
streamlit run main.py

# Technologies Used
# Tool	              Purpose
Python	              Base language
dlib	              Face embeddings
face_recognition	  Face matching
OpenCV	              Webcam & image processing
SQLite	              Attendance database
FPDF	              Generating PDF reports
Streamlit	          UI and dashboard

# Contributing
Contributions and improvements are welcome!
Feel free to open issues or submit pull requests.

# Licsense
This project is licensed under the MIT License — you can use, modify, and distribute it freely with attribution.

