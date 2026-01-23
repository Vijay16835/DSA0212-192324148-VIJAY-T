import cv2
import numpy as np
image = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.14 PM (1).jpeg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
kernel = np.ones((5, 5), np.uint8)
opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
cv2.imshow("Original Image", gray)
cv2.imshow("Binary Image", binary)
cv2.imshow("Opening Operation", opening)
cv2.waitKey(0)
cv2.destroyAllWindows()
