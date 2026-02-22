from PIL import Image

def encrypt_image():
    img = Image.open("Image.jpg")
    img = img.convert("RGB")
    pixels = img.load()

    width, height = img.size
    key = int(input("Enter encryption key (0-255): "))

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            pixels[x, y] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    img.save("encrypted.png")
    print("Image Encrypted Successfully!")

def decrypt_image():
    img = Image.open("encrypted.png")
    img = img.convert("RGB")
    pixels = img.load()

    width, height = img.size
    key = int(input("Enter decryption key: "))

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            pixels[x, y] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )

    img.save("decrypted.png")
    print("Image Decrypted Successfully!")

print("1. Encrypt Image")
print("2. Decrypt Image")
choice = input("Choose option (1 or 2): ")

if choice == "1":
    encrypt_image()
elif choice == "2":
    decrypt_image()
else:
    print("Invalid choice")