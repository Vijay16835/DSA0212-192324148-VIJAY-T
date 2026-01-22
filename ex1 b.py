import cv2
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1b.png")
if img is None:
    print("Error: Image not found")
    exit()
blur_img = cv2.GaussianBlur(img, (7, 7), 0)
cv2.imshow("Original Image", img)
cv2.imshow("Gaussian Blurred Image", blur_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
