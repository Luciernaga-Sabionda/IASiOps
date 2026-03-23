# Secret Rotator - Immune System
import secrets

def rotate_secret():
    return secrets.token_hex(32)

if __name__ == "__main__":
    new_secret = rotate_secret()
    print(f"New secret: {new_secret}")