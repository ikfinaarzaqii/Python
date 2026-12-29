import os
import cv2

image_path = os.path.join(os.path.dirname(__file__), "data", "barbie.jpg")
img = cv2.imread(image_path)

if img is None:
    raise FileNotFoundError(f"Cannot read image: {image_path}")

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

cv2.imshow("Original", img)
cv2.imshow("RGB Image", img_rgb)
cv2.waitKey(0)
cv2.destroyAllWindows()