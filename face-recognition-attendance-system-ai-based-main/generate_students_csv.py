import os
import pandas as pd

faces_dir = "data/faces"
students_csv = "data/students.csv"

if not os.path.exists(faces_dir):
    raise FileNotFoundError(f"{faces_dir} does not exist!")

student_folders = sorted([
    name for name in os.listdir(faces_dir)
    if os.path.isdir(os.path.join(faces_dir, name))
])

students_df = pd.DataFrame({
    "name": student_folders,
    "roll_no": list(range(101, len(student_folders) + 101))
})

students_df.to_csv(students_csv, index=False)
print(f"[SUCCESS] Saved {len(students_df)} students to {students_csv}")