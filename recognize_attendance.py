import cv2
import numpy as np
import os
from datetime import datetime
import pandas as pd
import pickle

# Load model and label map
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trained_model.yml")

with open("label_map.pkl", "rb") as f:
    label_map = pickle.load(f)
rev_label_map = {v: k for k, v in label_map.items()}  # Reverse: 0 → tamil

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Load or create CSV
csv_file = "attendance.csv"
if not os.path.exists(csv_file):
    df = pd.DataFrame(columns=["Name", "Time", "Date"])
else:
    df = pd.read_csv(csv_file)

# Webcam start
cam = cv2.VideoCapture(0)
marked_names_today = set(df[df['Date'] == datetime.now().strftime("%d-%m-%Y")]['Name'])

while True:
    ret, frame = cam.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    for (x,y,w,h) in faces:
        face_roi = gray[y:y+h, x:x+w]
        label_id, confidence = recognizer.predict(face_roi)

        name = label_map[label_id]
        color = (0, 255, 0)

        # Display name
        cv2.putText(frame, f"{name} ({int(confidence)})", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        cv2.rectangle(frame, (x,y), (x+w,y+h), color, 2)

        # Check if already marked today
        today_str = datetime.now().strftime("%d-%m-%Y")
        if name not in marked_names_today:
            time_str = datetime.now().strftime("%H:%M:%S")
            new_entry = {"Name": name, "Time": time_str, "Date": today_str}
            df = pd.concat([df, pd.DataFrame([new_entry])], ignore_index=True)
            marked_names_today.add(name)
            print(f"✅ Marked attendance for {name} at {time_str}")

    cv2.imshow("Face Recognition - Press 'q' to Quit", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

# Save CSV
df.to_csv(csv_file, index=False)
print("📁 Attendance saved to attendance.csv")
