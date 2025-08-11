from cryptography.fernet import Fernet
import os

# Генерация ключа: Fernet.generate_key()
KEY = os.getenv("ENCRYPTION_KEY", "your-32-byte-key-here================================")

fernet = Fernet(KEY.encode())

def encrypt_data( str) -> str:
    return fernet.encrypt(data.encode()).decode()

def decrypt_data(encrypted_ str) -> str:
    return fernet.decrypt(encrypted_data.encode()).decode()