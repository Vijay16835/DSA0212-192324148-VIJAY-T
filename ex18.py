import cv2
import numpy as np
import argparse
import os

parser = argparse.ArgumentParser(description="Sharpen image with Laplacian (positive center).")
parser.add_argument("-i", "--input", required=True, help="Input image path")
parser.add_argument("-o", "--output", default="sharpened.png", help="Output image path")
args = parser.parse_args()

img = cv2.imread(args.input, cv2.IMREAD_COLOR)
if img is None:
    raise SystemExit("Cannot read input image: " + args.input)

kernel = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]], dtype=np.float32)

sharpened = cv2.filter2D(img, ddepth=-1, kernel=kernel)
sharpened = np.clip(sharpened, 0, 255).astype(np.uint8)

out_path = args.output
cv2.imwrite(out_path, sharpened)
print("Saved:", os.path.abspath(out_path))