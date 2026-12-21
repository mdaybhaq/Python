
import cv2
import face_recognition
import os
import numpy as np

# Folder containing registered faces
KNOWN_FACES_DIR = "known_faces"

# Store face encodings and names
known_encodings = []
known_names = []

# Load registered faces
print("Loading registered faces...")

for filename in os.listdir(KNOWN_FACES_DIR):

    image_path = os.path.join(KNOWN_FACES_DIR, filename)

    image = face_recognition.load_image_file(image_path)

    encodings = face_recognition.face_encodings(image)

    if len(encodings) > 0:

        known_encodings.append(encodings[0])

        name = os.path.splitext(filename)[0]

        known_names.append(name)

        print("Registered:", name)

print("Face database loaded!")

# Start webcam
camera = cv2.VideoCapture(0)

while True:

    ret, frame = camera.read()

    if not ret:
        print("Camera not found!")
        break

    # Resize frame for faster processing
    small_frame = cv2.resize(
        frame,
        (0, 0),
        fx=0.25,
        fy=0.25
    )

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(
        small_frame,
        cv2.COLOR_BGR2RGB
    )

    # Detect faces
    face_locations = face_recognition.face_locations(
        rgb_frame
    )

    # Generate face encodings
    face_encodings = face_recognition.face_encodings(
        rgb_frame,
        face_locations
    )

    # Check every detected face
    for face_encoding, face_location in zip(
        face_encodings,
        face_locations
    ):

        name = "UNKNOWN"
        color = (0, 0, 255)

        # Compare with registered faces
        if len(known_encodings) > 0:

            distances = face_recognition.face_distance(
                known_encodings,
                face_encoding
            )

            best_match_index = np.argmin(distances)

            if distances[best_match_index] < 0.48:

                name = known_names[best_match_index]

                color = (0, 255, 0)

        # Get face coordinates
        top, right, bottom, left = face_location

        # Resize coordinates to original frame
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        # Draw rectangle around face
        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            color,
            3
        )

        # Draw name background
        cv2.rectangle(
            frame,
            (left, bottom - 35),
            (right, bottom),
            color,
            cv2.FILLED
        )

        # Display name
        cv2.putText(
            frame,
            name.upper(),
            (left + 5, bottom - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    # Display webcam output
    cv2.imshow(
        "AI Face Recognition System",
        frame
    )

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release camera
camera.release()

cv2.destroyAllWindows()
