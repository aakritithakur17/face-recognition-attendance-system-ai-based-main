import cv2
import face_recognition
import pickle
import os


def load_known_faces(encoding_path="data/encodings.pickle"):
    if not os.path.exists(encoding_path):
        raise FileNotFoundError(f"[ERROR] Encoding file not found at {encoding_path}")
    with open(encoding_path, "rb") as f:
        data = pickle.load(f)
    return data["encodings"], data["names"]


def recognize_faces(frame, known_encodings, known_names):
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    boxes = face_recognition.face_locations(rgb_small_frame)
    encodings = face_recognition.face_encodings(rgb_small_frame, boxes)

    recognized_names = []

    for encoding, box in zip(encodings, boxes):
        matches = face_recognition.compare_faces(known_encodings, encoding)
        name = "Unknown"
        if True in matches:
            matched_idxs = [i for i, match in enumerate(matches) if match]
            name_counts = {}
            for i in matched_idxs:
                name_counts[known_names[i]] = name_counts.get(known_names[i], 0) + 1
            name = max(name_counts, key=name_counts.get)

        recognized_names.append(name)

        # Draw box
        top, right, bottom, left = [v * 4 for v in box]
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)

    return recognized_names, frame