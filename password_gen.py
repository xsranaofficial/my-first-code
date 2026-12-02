import random
import string

print("=== Strong Password Generator ===")
length = int(input("Password koto okkhorer hobe? (Jemon: 8, 12): "))

chars = string.ascii_letters + string.digits + "!@#$%&*"
password = "".join(random.choice(chars) for _ in range(length))

print("\nApnar Notun Password:", password)
