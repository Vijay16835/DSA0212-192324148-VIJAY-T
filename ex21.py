import cv2
import numpy as np
image = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1d.png")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
Gx = np.array([[-1, -2, -1],
               [ 0,  0,  0],
               [ 1,  2,  1]])

Gy = np.array([[-1,  0,  1],
               [-2,  0,  2],
               [-1,  0,  1]])
grad_x = cv2.filter2D(gray, cv2.CV_64F, Gx)
grad_y = cv2.filter2D(gray, cv2.CV_64F, Gy)
gradient = np.sqrt(grad_x**2 + grad_y**2)
gradient = cv2.convertScaleAbs(gradient)
sharpened = cv2.add(gray, gradient)
cv2.imshow("Original Image", gray)
cv2.imshow("Gradient Image", gradient)
cv2.imshow("Sharpened Image (Gradient Masking)", sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()
