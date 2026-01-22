import cv2
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1a.png")
if img is None:
    print("Error: Image not found")
    exit()
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Original Image", img)
cv2.imshow("Grayscale Image", gray_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
