import cv2
import numpy as np

# fungsi untuk mencari batas warna dalam HSV
def get_limits(color):
    c = np.uint8([[color]])
    hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    hue = int(hsv[0][0][0])

    lower = np.array([max(hue - 10, 0), 100, 100], dtype=np.uint8)
    upper = np.array([min(hue + 10, 179), 255, 255], dtype=np.uint8)
    return lower, upper

yellow = (0, 255, 255)  # kuning dalam BGR
lower_limit = np.array([16, 150, 80], dtype=np.uint8)
upper_limit = np.array([35, 255, 255], dtype=np.uint8)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Kamera tidak terbaca")
        break

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv_frame, lower_limit, upper_limit)
    result = cv2.bitwise_and(frame, frame, mask=mask)

    cv2.imshow('Webcam Feed', frame)
    cv2.imshow('Result', result)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()