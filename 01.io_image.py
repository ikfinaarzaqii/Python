import os
import cv2

image_path = os.path.join('.','data', 'bird.png')
img = cv2.imread(image_path)

if img is None:
    raise FileNotFoundError(f"Could not read image: {image_path}")

cv2.imwrite(os.path.join('.', 'data', 'bird_out.png'), img)  # path AND image
cv2.imshow('frame', img)
cv2.waitKey(0)
cv2.destroyAllWindows()