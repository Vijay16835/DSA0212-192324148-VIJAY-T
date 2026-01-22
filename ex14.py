import cv2
import numpy as np
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.19 PM.jpeg")
if img is None:
    print("Error: Image not found")
    exit()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
sobel_y = cv2.Sobel(
    blur,
    cv2.CV_64F,   
    0,            
    1,            
    ksize=3
)
sobel_y = np.absolute(sobel_y)
sobel_y = np.uint8(sobel_y)
cv2.imshow("Original Image", img)
cv2.imshow("Sobel Edge Detection - Y Axis", sobel_y)
cv2.waitKey(0)
cv2.destroyAllWindows()
