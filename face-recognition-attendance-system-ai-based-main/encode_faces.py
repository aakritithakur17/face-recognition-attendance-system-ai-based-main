import face_recognition
import os
import cv2
import pickle

def encode_faces_from_folder(folder_path="data/faces", output_path="data/encodings.pickle"):
    known_encodings = []
    known_names = []

    print(f"[INFO] Looking for folders inside: {folder_path}")
    for person_name in os.listdir(folder_path):
        person_folder = os.path.join(folder_path, person_name)
        if not os.path.isdir(person_folder):
            print(f"[SKIP] {person_folder} is not a folder.")
            continue

        print(f"[INFO] Processing folder: {person_name}")
        for image_name in os.listdir(person_folder):
            image_path = os.path.join(person_folder, image_name)
            print(f"[INFO] Reading image: {image_path}")
            image = cv2.imread(image_path)
            if image is None:
                print(f"[ERROR] Failed to load image: {image_path}")
                continue

            rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            boxes = face_recognition.face_locations(rgb, model='hog')
            encodings = face_recognition.face_encodings(rgb, boxes)

            print(f"[INFO] Found {len(encodings)} face(s) in {image_name}")
            for encoding in encodings:
                known_encodings.append(encoding)
                known_names.append(person_name)

    if known_encodings:
        data = {"encodings": known_encodings, "names": known_names}
        with open(output_path, "wb") as f:
            pickle.dump(data, f)
        print(f"[SUCCESS] Encodings saved to {output_path}")
    else:
        print("[WARNING] No faces encoded. Please check image quality or path.")
        
# Run function
encode_faces_from_folder()
