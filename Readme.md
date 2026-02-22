# PRODIGY_CS_02 - Image Encryption & Decryption Tool

# Overview
This project is a simple Image Encryption and Decryption tool built using Python and the Pillow (PIL) library.  
It modifies the RGB pixel values of an image using a numeric key (0–255) to encrypt and decrypt the image.

This project demonstrates:
- Image processing
- Pixel manipulation
- Modular arithmetic
- File handling in Python

---

# Technologies Used
- Python 3
- Pillow (PIL)

---

# Working Principle

* Encryption Process
- The program loads an image file (e.g., Image.jpg).
- Converts it to RGB format.
- Takes a user-defined encryption key (0–255).
- Adds the key to each pixel’s R, G, B values.
- Uses modulo 256 to keep RGB values within valid range.
- Saves the result as `encrypted.png`.

# Decryption Process
- Loads `encrypted.png`.
- Takes the same key used for encryption.
- Subtracts the key from each pixel’s R, G, B values.
- Uses modulo 256.
- Saves the result as `decrypted.png`.

* Note: The same key must be used for both encryption and decryption.


---

# How To Run

1. Install required library:
   
   pip install pillow

2. Placing image file (e.g., Image.jpg) in the same folder as the Python script.

3. Run the program:

   python Image_Encryption.py

4. Choose:
   - 1 → Encrypt Image
   - 2 → Decrypt Image

5. Enter a key between 0–255.

---
# Future Improvements
- Add graphical user interface (GUI)
- Support multiple image formats
- Implement stronger encryption algorithms
- Add input validation for better security

---

# Author
Rutika Khaire  
Cyber Security Internship - Task 02
