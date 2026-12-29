import os
import cv2

image_path = os.path.join(os.path.dirname(__file__), "data", "write.png")
img = cv2.imread(image_path)    

img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

thresh = cv2.adaptiveThreshold(img_gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 21, 30)  # Apply adaptive thresholding to the grayscale image   



cv2.imshow("Original Image", img)
cv2.imshow("Grayscale Image", img_gray)
cv2.imshow("Threshold Image", thresh)
cv2.waitKey(0)