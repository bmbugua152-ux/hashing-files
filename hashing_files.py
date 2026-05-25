
import hashlib


def save_hash():
    with open('file_hash.txt', 'rb') as f:
        file_data = f.read()
        file_hash = hashlib.sha256(file_data).hexdigest()

    with open('file_hashed.txt', 'w') as f:
        f.write(file_hash)
    print("File hash saved.")
    
def check_integrity():
    with open('file_hashed.txt', 'r') as f:
        saved_hash = f.read().strip()
    with open('file_hash.txt', 'rb') as f:
        file_data = f.read()
        current_hash = hashlib.sha256(file_data).hexdigest()
    if saved_hash == current_hash:
        print("File integrity verified.") 
    else:
        print("File integrity compromised.")
if __name__ == "__main__":
    save_hash()
    check_integrity()
