import os
import cv2

image_path = os.path.join(os.path.dirname(__file__), "data", "papan.png")
img = cv2.imread(image_path)

h, w = img.shape[:2]  # tinggi dan lebar gambar

# garis hijau
cv2.line(img, (0, 0), (w // 3, h // 3), (0, 255, 0), 5)

# kotak biru
cv2.rectangle(img, (w // 2, h // 10), (w - 20, h // 3), (255, 0, 0), 3)

# lingkaran merah di tengah
cv2.circle(img, (w // 2, h // 2), min(h, w) // 4, (0, 0, 255), 5)

#text
cv2.putText(img, "Hey Youuu!", (w // 4, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
cv2.imshow("Gambar", img)
cv2.waitKey(0)
cv2.destroyAllWindows()