import cv2
import numpy as np
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.20 PM.jpeg")
if img is None:
    print("Error: Image not found")
    exit()
rows, cols = img.shape[:2]
src_points = np.float32([
    [50, 50],
    [cols - 50, 50],
    [50, rows - 50],
    [cols - 50, rows - 50]
])
dst_points = np.float32([
    [0, 0],
    [cols, 0],
    [0, rows],
    [cols, rows]
])
perspective_matrix = cv2.getPerspectiveTransform(src_points, dst_points)
perspective_img = cv2.warpPerspective(img, perspective_matrix, (cols, rows))
cv2.imshow("Original Image", img)
cv2.imshow("Perspective Transformed Image", perspective_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
