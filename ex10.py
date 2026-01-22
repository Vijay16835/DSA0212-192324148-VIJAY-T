import cv2
import numpy as np
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.14 PM (1).jpeg")
if img is None:
    print("Error: Image not found")
    exit()
height, width = img.shape[:2]
src_points = np.float32([
    [100, 100],
    [width - 100, 100],
    [width - 100, height - 100],
    [100, height - 100]
])
dst_points = np.float32([
    [0, 0],
    [width, 50],
    [width - 50, height],
    [50, height - 50]
])
homography_matrix, status = cv2.findHomography(src_points, dst_points)
transformed_img = cv2.warpPerspective(img, homography_matrix, (width, height))
cv2.imshow("Original Image", img)
cv2.imshow("Homography Transformed Image", transformed_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
