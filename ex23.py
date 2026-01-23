import cv2
source = cv2.imread("frame_10.jpg")
destination = cv2.imread("frame_20.jpg")
if source is None:
    print("Error: Could not load source image")
    exit(1)
if destination is None:
    print("Error: Could not load destination image")
    exit(1)
crop = source[50:200, 100:300]
h, w, _ = crop.shape
destination[100:100+h, 150:150+w] = crop
cv2.imshow("Source Image", source)
cv2.imshow("Cropped Region", crop)
cv2.imshow("Final Image (Pasted)", destination)
cv2.imwrite("cropped_pasted_output.jpg", destination)
cv2.waitKey(0)
cv2.destroyAllWindows()
