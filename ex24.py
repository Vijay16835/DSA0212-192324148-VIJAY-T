import cv2
import numpy as np
image = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.20 PM.jpeg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
kernel = np.array([[-1, -1, -1],
                   [-1,  8, -1],
                   [-1, -1, -1]])
boundary = cv2.filter2D(gray, -1, kernel)
cv2.imshow("Original Image", gray)
cv2.imshow("Boundary Detected Image", boundary)
cv2.waitKey(0)
cv2.destroyAllWindows()
