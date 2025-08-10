import cv2
import os
import numpy as np
from PIL import Image

dataset_path = 'dataset'
recognizer = cv2.face.LBPHFaceRecognizer_create()
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

faces = []
labels = []
label_map = {}
current_id = 0

for root, dirs, files in os.walk(dataset_path):
    for name in dirs:
        folder_path = os.path.join(root, name)
        label_map[current_id] = name  # Example: {0: 'tamil', 1: 'saranya'}

        for img_name in os.listdir(folder_path):
            img_path = os.path.join(folder_path, img_name)
            img = Image.open(img_path).convert('L')  # grayscale
            img_np = np.array(img, 'uint8')

            faces.append(img_np)
            labels.append(current_id)

        current_id += 1

# Train the model
recognizer.train(faces, np.array(labels))
recognizer.save("trained_model.yml")

# Save label map
import pickle
with open("label_map.pkl", "wb") as f:
    pickle.dump(label_map, f)

print("✅ Training completed and model saved!")
