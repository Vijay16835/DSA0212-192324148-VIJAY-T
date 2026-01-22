import cv2
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1d.png")
if img is None:
    print("Error: Image not found")
    exit()
height, width = img.shape[:2]
scale_up = 1.5     
scale_down = 0.5   
bigger_img = cv2.resize(
    img,
    (int(width * scale_up), int(height * scale_up)),
    interpolation=cv2.INTER_LINEAR
)
smaller_img = cv2.resize(
    img,
    (int(width * scale_down), int(height * scale_down)),
    interpolation=cv2.INTER_AREA
)
cv2.imshow("Original Image", img)
cv2.imshow("Bigger Image", bigger_img)
cv2.imshow("Smaller Image", smaller_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
