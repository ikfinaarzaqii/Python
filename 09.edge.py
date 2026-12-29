import os
from pickletools import uint8
import cv2
import numpy as np

image_path = os.path.join(os.path.dirname(__file__), "data", "player.png")
img = cv2.imread(image_path)

image_edges = cv2.Canny(img, 100, 200)  # Apply Canny edge detection with specified thresholds

image_edge_dilated = cv2.dilate(image_edges, np.ones((5,5), dtype=np.uint8))  # Dilate the edges to make them more pronounced
image_edge_eroded = cv2.erode(image_edge_dilated, np.ones((5,5), dtype=np.uint8))  # Erode the dilated edges to refine them

cv2.imshow("Original Image", img)
cv2.imshow("Edge Image", image_edges)
cv2.imshow("Dilated Edge Image", image_edge_dilated)
cv2.imshow("Eroded Edge Image", image_edge_eroded)
cv2.waitKey(0)