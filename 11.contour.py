import os
import cv2

image_path = os.path.join(os.path.dirname(__file__), "data", "contour.png")
img = cv2.imread(image_path)

img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # Convert the image to grayscale   
ret, thresh = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY_INV)  # Apply binary thresholding to the image
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)  # Find contours in the thresholded image

for cntr in contours:
    if cv2.contourArea(cntr) < 50:  # Filter out small contours based on area
        continue
    #cv2.drawContours(img, [cntr], 0, (0, 255, 0), 2)  # Draw each contour on the original image with green color and thickness of 2     
    x1, y1, w, h = cv2.boundingRect(cntr)  # Get the bounding rectangle for each contour
    cv2.rectangle(img, (x1, y1), (x1 + w, y1 + h), (0, 255, 0), 2)  # Draw the bounding rectangle on the original image with green color and thickness of 2

cv2.imshow("Original Image", img)
cv2.imshow("Threshold Image", thresh)
cv2.waitKey(0)