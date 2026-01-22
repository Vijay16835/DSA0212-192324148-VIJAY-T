import cv2
import numpy as np
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.15 PM.jpeg")
if img is None:
    print("Error: Image not found")
    exit()
h, w = img.shape[:2]
src_pts = np.array([
    [100, 100],
    [w - 100, 100],
    [w - 100, h - 100],
    [100, h - 100]
], dtype=np.float32)
dst_pts = np.array([
    [0, 0],
    [w, 50],
    [w - 50, h],
    [50, h - 50]
], dtype=np.float32)
A = []
for i in range(4):
    x, y = src_pts[i]
    xp, yp = dst_pts[i]
    A.append([-x, -y, -1, 0, 0, 0, x*xp, y*xp, xp])
    A.append([0, 0, 0, -x, -y, -1, x*yp, y*yp, yp])
A = np.array(A)
U, S, Vt = np.linalg.svd(A)
H = Vt[-1].reshape(3, 3)
H = H / H[2, 2]
transformed_img = cv2.warpPerspective(img, H, (w, h))
cv2.imshow("Original Image", img)
cv2.imshow("DLT Transformed Image", transformed_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
