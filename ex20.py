import cv2
import numpy as np
image = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1b.png")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
A = 1.5   # A >= 1
high_boost_mask = np.array([[0, -1, 0],
                             [-1, A + 4, -1],
                             [0, -1, 0]])
sharpened = cv2.filter2D(gray, -1, high_boost_mask)
cv2.imshow("Original Image", gray)
cv2.imshow("High-Boost Sharpened Image", sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()
