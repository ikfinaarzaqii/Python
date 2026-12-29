import os
import cv2

image_path = os.path.join(os.path.dirname(__file__), "data", "barbie.jpg")
img = cv2.imread(image_path)

if img is None:
    raise FileNotFoundError(f"Could not read image: {image_path}")

print("Original:", img.shape)

# Define the coordinates for cropping (x, y, width, height)
x, y, w, h = 50, 50, 200, 200
cropped = img[y:y+h, x:x+w]

print("Cropped:", cropped.shape)

cv2.imshow("Original", img)
cv2.imshow("Cropped", cropped)
cv2.waitKey(0)
cv2.destroyAllWindows()