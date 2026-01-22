import cv2
import numpy as np
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1b.png")
if img is None:
    print("Error: Image not found")
    exit()
height, width = img.shape[:2]
tx = 100  
ty = 50   
translation_matrix = np.float32([
    [1, 0, tx],
    [0, 1, ty]
])
moved_img = cv2.warpAffine(img, translation_matrix, (width, height))
cv2.imshow("Original Image", img)
cv2.imshow("Moved Image", moved_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
