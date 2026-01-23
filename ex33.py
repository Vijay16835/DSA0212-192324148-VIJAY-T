import cv2
cap = cv2.VideoCapture("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/vs python/WhatsApp Video 2026-01-22 at 9.52.22 AM.mp4")
frames = []
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frames.append(frame)
cap.release()
for frame in reversed(frames):
    cv2.imshow("Reverse Video Playback", frame)
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
