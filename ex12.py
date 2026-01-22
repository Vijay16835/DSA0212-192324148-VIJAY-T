import cv2
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.17 PM.jpeg")
if img is None:
    print("Error: Image not found")
    exit()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blur, 50, 150)
cv2.imshow("Original Image", img)
cv2.imshow("Canny Edge Detection", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
