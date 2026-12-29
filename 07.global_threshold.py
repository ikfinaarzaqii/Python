import os
import cv2

image_path = os.path.join(os.path.dirname(__file__), "data", "bear.png")
img = cv2.imread(image_path)

img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, thresh = cv2.threshold(img_gray, 80, 255, cv2.THRESH_BINARY)

thresh = cv2.blur(thresh, (10, 10))  # Apply a blur to the thresholded image to smooth edges  
ret, thresh = cv2.threshold(thresh, 80, 255, cv2.THRESH_BINARY)  # Reapply thresholding after blurring  

cv2.imshow("Grayscale Image", img_gray)
cv2.imshow("Threshold Image", thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()