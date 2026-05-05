# # pdf_report.py
# from fpdf import FPDF
# import sqlite3
# import os
# from datetime import datetime

# def generate_pdf_report(db_path='data/attendance.db', output_path='data/attendance_report.pdf'):
#     conn = sqlite3.connect(db_path)
#     cursor = conn.cursor()
#     cursor.execute("SELECT * FROM attendance ORDER BY timestamp DESC")
#     rows = cursor.fetchall()
#     conn.close()

#     pdf = FPDF()
#     pdf.add_page()
#     pdf.set_font("Arial", size=12)
#     pdf.cell(200, 10, txt="Attendance Report", ln=True, align='C')
#     pdf.ln(10)

#     for row in rows:
#         # row = (id, name, timestamp)
#         _, name, timestamp = row  # ignore id
#         formatted_time = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S").strftime("%d-%m-%Y %H:%M")
#         pdf.cell(200, 10, txt=f"{name} - {formatted_time}", ln=True)

#     pdf.output(output_path)
#     return output_path


# pdf_report.py
from fpdf import FPDF
import sqlite3
from datetime import datetime

def generate_pdf_report(db_path='data/attendance.db', output_path='data/attendance_report.pdf'):
    # Fetch data
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Fetch all students (unique names)
    cursor.execute("SELECT DISTINCT name FROM attendance")
    all_present_names = [row[0] for row in cursor.fetchall()]

    # Prepare Present/Absent for today
    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("SELECT name FROM attendance WHERE DATE(timestamp) = ?", (today,))
    today_present = {row[0] for row in cursor.fetchall()}

    conn.close()

    # Prepare PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Attendance Report", ln=True, align="C")

    pdf.set_font("Arial", "", 12)
    pdf.ln(5)
    pdf.cell(0, 10, f"Date: {datetime.now().strftime('%d-%m-%Y')}", ln=True)

    pdf.ln(5)

    # Table Header
    pdf.set_font("Arial", "B", 12)
    pdf.set_fill_color(200, 220, 255)
    pdf.cell(60, 10, "Name", border=1, fill=True, align="C")
    pdf.cell(40, 10, "Status", border=1, fill=True, align="C")
    pdf.cell(60, 10, "Timestamp", border=1, fill=True, align="C")
    pdf.ln()

    pdf.set_font("Arial", "", 12)

    # Fill rows
    for name in sorted(all_present_names):  
        status = "Present" if name in today_present else "Absent"

        # Get timestamp if present
        if status == "Present":
            timestamp_query = f"SELECT timestamp FROM attendance WHERE name='{name}' ORDER BY timestamp DESC LIMIT 1"
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute(timestamp_query)
            timestamp = cursor.fetchone()[0]
            conn.close()

            timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S").strftime("%d-%m-%Y %H:%M")
        else:
            timestamp = "---"

        # Row
        pdf.cell(60, 10, name, border=1)
        pdf.cell(40, 10, status, border=1, align="C")
        pdf.cell(60, 10, timestamp, border=1, align="C")
        pdf.ln()

    pdf.output(output_path)
    return output_path
