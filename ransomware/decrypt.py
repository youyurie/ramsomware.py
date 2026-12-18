from cryptography.fernet import Fernet
import os

def load_key():
    return open("secret.key", "rb").read()

def decrypt_message(archive,key):
    f = Fernet(key)
    with open(archive, "rb") as file:
        encrypted = file.read()
        decrypted = f.decrypt(encrypted)
    with open(archive, "wb") as decrypted_file:
        decrypted_file.write(decrypted)

def find_files(directory):
    list_of_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            path = os.path.join(root, file)
            if file != "ransomware.py" and not file.endswith((".key", ".py")):
                list_of_files.append(path)
    return list_of_files

def main():
    key = load_key()
    files = find_files("test_files")
    for file in files:
        decrypt_message(file, key)
    print("Arquivos descriptografados!")
if __name__ == "__main__":
    main()
