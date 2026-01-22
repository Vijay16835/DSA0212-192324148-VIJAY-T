import cv2
import numpy as np
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1d.png")
if img is None:
    print("Error: Image not found")
    exit()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 50, 150)
kernel = np.ones((5, 5), np.uint8)
dilated_img = cv2.dilate(edges, kernel, iterations=1)
cv2.imshow("Original Image", img)
cv2.imshow("Canny Edges", edges)
cv2.imshow("Dilated Image", dilated_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
