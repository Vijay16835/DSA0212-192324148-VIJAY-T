import cv2
import numpy as np
image = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.19 PM.jpeg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
kernel = np.ones((5, 5), np.uint8)
black_hat = cv2.morphologyEx(binary, cv2.MORPH_BLACKHAT, kernel)
cv2.imshow("Original Image", gray)
cv2.imshow("Binary Image", binary)
cv2.imshow("Black Hat Image", black_hat)
cv2.waitKey(0)
cv2.destroyAllWindows()
