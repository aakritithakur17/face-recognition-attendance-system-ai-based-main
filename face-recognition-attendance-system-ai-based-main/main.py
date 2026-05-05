import streamlit as st
import cv2
import os
import pandas as pd
from datetime import datetime

from face_recognition_module import recognize_faces, load_known_faces
from db import init_db, mark_attendance, fetch_attendance_by_date
from pdf_report import generate_pdf_report

# Load student data from CSV
STUDENT_CSV = "data/students.csv"

def load_students():
    if os.path.exists(STUDENT_CSV):
        return pd.read_csv(STUDENT_CSV)
    return pd.DataFrame(columns=["name", "roll_no"])

students_df = load_students()
students_list = students_df["name"].tolist()

# Initialize DB
init_db()

st.set_page_config(page_title="AI Attendance System", layout="centered")
st.title("📸 AI-Based Attendance System")

# Track camera state
if "camera_active" not in st.session_state:
    st.session_state.camera_active = False

# Sidebar navigation
menu = st.sidebar.radio("Navigation", ["📷 Attendance", "📊 View Log", "📝 Export PDF"])

# --- CAMERA MODULE ---
if menu == "📷 Attendance":
    st.subheader("Start Webcam to Mark Attendance")

    start_btn = st.button("Start Camera")
    stop_btn = st.button("Stop Camera")

    if start_btn:
        st.session_state.camera_active = True

    if stop_btn:
        st.session_state.camera_active = False

    if st.session_state.camera_active:
        known_encodings, known_names = load_known_faces()
        marked_names = set()
        cap = cv2.VideoCapture(0)
        stframe = st.empty()

        while st.session_state.camera_active:
            ret, frame = cap.read()
            if not ret:
                st.error("Failed to grab frame")
                break

            recognized_names, processed_frame = recognize_faces(frame, known_encodings, known_names)

            for name in recognized_names:
                if name != "Unknown" and name not in marked_names:
                    mark_attendance(name)
                    marked_names.add(name)

            stframe.image(processed_frame, channels="BGR")

            # Allow Streamlit button press to stop loop
            if not st.session_state.camera_active:
                break

        cap.release()
        cv2.destroyAllWindows()

# --- VIEW LOG MODULE ---
elif menu == "📊 View Log":
    st.subheader("📅 Attendance Records")
    today = datetime.now().strftime("%Y-%m-%d")
    attended_today = fetch_attendance_by_date(today)

    # Create full student list with present/absent
    full_df = students_df.copy()
    full_df["Date"] = today
    full_df["Status"] = full_df["name"].apply(lambda x: "✅ Present" if x in attended_today else "❌ Absent")

    full_df.columns = ["Name", "Roll No", "Date", "Status"]
    full_df.index = range(1, len(full_df) + 1)
    st.table(full_df[["Roll No", "Name", "Date", "Status"]])

# --- EXPORT PDF MODULE ---
elif menu == "📝 Export PDF":
    st.subheader("📄 Export Attendance Report")
    if st.button("Generate PDF"):
        file_path = generate_pdf_report()
        if file_path:
            with open(file_path, "rb") as f:
                st.download_button("Download Report", f, file_name=os.path.basename(file_path))
        else:
            st.error("Failed to generate PDF.")