import face_recognition
import os
from crypto_utils import load_data, save_data

name = input("Enter user name: ").strip()
image_path = input("Enter image path: ").strip()

if not os.path.exists(image_path):
    print("Image not found.")
    exit()

image = face_recognition.load_image_file(image_path)
locations = face_recognition.face_locations(image)

# Validation: exactly one face
if len(locations) != 1:
    print("Image must contain exactly ONE face.")
    exit()

encoding = face_recognition.face_encodings(image, locations)[0]

data = load_data()

# Prevent duplicate registration
if name in data["names"]:
    print("User already registered.")
    exit()

data["names"].append(name)
data["encodings"].append(encoding)

save_data(data)

print("✅ User registered securely (no image stored, encrypted encoding saved).")
