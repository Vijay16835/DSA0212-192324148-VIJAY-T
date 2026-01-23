import cv2
import numpy as np
image = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1c.png")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
unsharp_mask = cv2.subtract(gray, blurred)
sharpened = cv2.add(gray, unsharp_mask)
cv2.imshow("Original Image", gray)
cv2.imshow("Blurred Image", blurred)
cv2.imshow("Unsharp Mask", unsharp_mask)
cv2.imshow("Sharpened Image (Unsharp Masking)", sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()
