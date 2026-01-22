import cv2
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1e.png")
r=cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
a=cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
cv2.imshow("Original Image", img)
cv2.imshow("r",r)
cv2.imshow("a",a)
cv2.waitKey(0)
cv2.destroyAllWindows()
