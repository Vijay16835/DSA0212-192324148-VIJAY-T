import cv2
import numpy as np
cap = cv2.VideoCapture("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/WhatsApp Video 2026-01-21 at 6.53.23 PM.mp4")
if not cap.isOpened():
    print("Error: Could not open video")
    exit()
ret, frame = cap.read()
if not ret:
    print("Error: Cannot read video")
    exit()

height, width = frame.shape[:2]
src_points = np.float32([
    [100, 100],
    [width - 100, 100],
    [100, height - 100],
    [width - 100, height - 100]
])
dst_points = np.float32([
    [0, 0],
    [width, 0],
    [0, height],
    [width, height]
])
perspective_matrix = cv2.getPerspectiveTransform(src_points, dst_points)
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    transformed_frame = cv2.warpPerspective(frame, perspective_matrix, (width, height))
    cv2.imshow("Original Video", frame)
    cv2.imshow("Perspective Transformed Video", transformed_frame)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
