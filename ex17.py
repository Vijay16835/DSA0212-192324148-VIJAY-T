import os
import cv2
import numpy as np
img_path = "C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.14 PM (1).jpeg"
if not os.path.exists(img_path):
    raise FileNotFoundError(f"Image not found: {img_path}")
img = cv2.imread(img_path, cv2.IMREAD_COLOR)
if img is None:
    raise FileNotFoundError(f"Failed to load image: {img_path}")
kernel_diag = np.array([[1, 1, 1],
                        [1, -8, 1],
                        [1, 1, 1]], dtype=np.float32)
lap = cv2.filter2D(img.astype(np.float32), ddepth=cv2.CV_32F, kernel=kernel_diag)
alpha = 0.3  
sharpened = img.astype(np.float32) - alpha * lap
sharpened = np.clip(sharpened, 0, 255).astype(np.uint8)
cv2.imshow('Original', img)
cv2.imshow('Sharpened (Diagonal Neighbors)', sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()