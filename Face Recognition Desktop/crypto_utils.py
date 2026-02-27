from cryptography.fernet import Fernet
import os
import pickle

KEY_FILE = "secret.key"
DATA_FILE = "encodings.enc"

def load_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    else:
        with open(KEY_FILE, "rb") as f:
            key = f.read()
    return key

def load_data():
    key = load_key()
    fernet = Fernet(key)

    if not os.path.exists(DATA_FILE):
        return {"names": [], "encodings": []}

    with open(DATA_FILE, "rb") as f:
        encrypted = f.read()

    decrypted = fernet.decrypt(encrypted)
    return pickle.loads(decrypted)

def save_data(data):
    key = load_key()
    fernet = Fernet(key)

    serialized = pickle.dumps(data)
    encrypted = fernet.encrypt(serialized)

    with open(DATA_FILE, "wb") as f:
        f.write(encrypted)
