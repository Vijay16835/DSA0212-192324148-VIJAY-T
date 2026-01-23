import cv2
image = cv2.imread("C:/Users/tthul/OneDrive/Desktop/AIDS Vijay folder/1c.png")
watermark_text = "© SIMATS"
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 1
color = (255, 255, 255)  
thickness = 2
h, w, _ = image.shape
x = w - 250
y = h - 20
watermarked_image = cv2.putText(image, watermark_text, (x, y),
                                font, font_scale, color, thickness, cv2.LINE_AA)
cv2.imshow("Original Image", image)
cv2.imshow("Watermarked Image", watermarked_image)
cv2.imwrite("watermarked_output.jpg", watermarked_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
