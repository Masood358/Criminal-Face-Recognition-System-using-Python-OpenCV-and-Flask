import face_recognition
import os

DATASET_DIR = "dataset"

known_encodings = []
known_names = []

def load_dataset():
    for person_name in os.listdir(DATASET_DIR):
        person_path = os.path.join(DATASET_DIR, person_name)

        if not os.path.isdir(person_path):
            continue

        for image_name in os.listdir(person_path):
            image_path = os.path.join(person_path, image_name)

            try:
                image = face_recognition.load_image_file(image_path)
                encodings = face_recognition.face_encodings(image)

                if len(encodings) > 0:
                    known_encodings.append(encodings[0])
                    known_names.append(person_name)

            except:
                pass

def recognize_face(image_path):
    if not known_encodings:
        load_dataset()

    try:
        image = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(image)

        if len(encodings) == 0:
            return "No face detected ❌"

        unknown_encoding = encodings[0]

        distances = face_recognition.face_distance(known_encodings, unknown_encoding)

        best_match_index = distances.argmin()
        best_distance = distances[best_match_index]

        confidence = (1 - best_distance) * 100
        confidence = round(confidence, 2)

        threshold = 0.6

        if best_distance < threshold:
            return f"Match Found ✅ → {known_names[best_match_index]} ({confidence}% Confidence)"

        return f"Unknown Person ❌ ({confidence}% Confidence)"

    except Exception as e:
        return f"Error: {str(e)}"
