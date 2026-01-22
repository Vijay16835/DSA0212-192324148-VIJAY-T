import cv2
import numpy as np

# Read the input image
img = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Image 2026-01-21 at 6.42.14 PM.jpeg")

# Check if image is loaded
if img is None:
    print("Error: Image not found")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply Gaussian Blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Apply Sobel operator along X-axis
sobel_x = cv2.Sobel(
    blur,
    cv2.CV_64F,   # Output image depth
    1,            # dx = 1
    0,            # dy = 0
    ksize=3
)

# Convert to absolute values
sobel_x = np.absolute(sobel_x)
sobel_x = np.uint8(sobel_x)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Sobel Edge Detection - X Axis", sobel_x)

# Wait and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
