import os
import cv2

image_path = os.path.join(os.path.dirname(__file__), "data", "barbie.jpg")
image = cv2.imread(image_path)

kernel_size = (7, 7)  # Define the kernel size for blurring,semakin besar angkanya semakin blur hasilnya

blurred = cv2.blur(image, kernel_size)
gaussian_blurred = cv2.GaussianBlur(image, kernel_size, 0)  # Apply Gaussian blur with the same kernel size

size = (600, 400)  # Define the desired size for resizing
resized_image = cv2.resize(image, size)
cv2.imshow("Original", image)
cv2.imshow("Blurred Image", blurred)
cv2.imshow("Gaussian Blurred Image", gaussian_blurred)
cv2.imshow("Resized Image", resized_image)
cv2.waitKey(0)
cv2.destroyAllWindows() 

