from cryptography.fernet import Fernet
import base64
import os

def generate_key():
    # Generate a new encryption key and save it to a file.
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    return key

def load_key():
    # Load the encryption key from a file or generate a new one if it doesn't exist.
    if os.path.exists("secret.key"):
        with open("secret.key", "rb") as key_file:
            return key_file.read()
    else:
        return generate_key() 

def encrypt_message(message, key):
    # Encrypt a message using the provided key.
    f = Fernet(key)
    encrypted_message = f.encrypt(message.encode())
    return encrypted_message

def decrypt_message(encrypted_message, key):
    # Decrypt a message using the provided key.
    f = Fernet(key)
    try:
        decrypted_message = f.decrypt(encrypted_message).decode()
        return decrypted_message
    except Exception as e:
        return f"Decryption failed: {str(e)}"

def main():
    print("Message Encryption/Decryption App")
    print("--------------------------------")
    
    # Load or generate the encryption key
    key = load_key()
    print("Encryption key loaded (saved as 'secret.key').")
    
    while True:
        print("\nOptions:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")
        
        if choice == "1":
            message = input("Enter the message to encrypt: ")
            encrypted = encrypt_message(message, key)
            encrypted_b64 = base64.b64encode(encrypted).decode()  # Encode to base64 for readable output
            print(f"Encrypted message (base64): {encrypted_b64}")
        
        elif choice == "2":
            encrypted_b64 = input("Enter the base64-encoded encrypted message: ")
            try:
                encrypted = base64.b64decode(encrypted_b64)  # Decode from base64
                decrypted = decrypt_message(encrypted, key)
                print(f"Decrypted message: {decrypted}")
            except Exception as e:
                print(f"Error: Invalid base64 input or decryption failed. {str(e)}")
        
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()