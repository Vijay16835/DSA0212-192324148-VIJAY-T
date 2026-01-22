import cv2
import numpy as np
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.13 PM (2).jpeg")
if img is None:
    print("Error: Image not found")
    exit()
rows, cols = img.shape[:2]
src_points = np.float32([
    [50, 50],
    [200, 50],
    [50, 200]
])
dst_points = np.float32([
    [10, 100],
    [200, 50],
    [100, 250]
])
affine_matrix = cv2.getAffineTransform(src_points, dst_points)
affine_img = cv2.warpAffine(img, affine_matrix, (cols, rows))
cv2.imshow("Original Image", img)
cv2.imshow("Affine Transformed Image", affine_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
