import cv2
import numpy as np
img_path = "C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.14 PM (1).jpeg"
img = cv2.imread(img_path, cv2.IMREAD_COLOR)
if img is None:
    raise FileNotFoundError(f"Image not found: {img_path}")

kernel = np.array([[0, 1, 0],
                   [1, -4, 1],
                   [0, 1, 0]])
sharpened = cv2.filter2D(img, -1, kernel)
cv2.imshow('Original', img)
cv2.imshow('Sharpened (Negative Center)', sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()