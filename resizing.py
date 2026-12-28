from pathlib import Path
import cv2

path = Path(__file__).parent / "data" / "barbie.jpg"
img = cv2.imread(str(path))

if img is None:
    raise FileNotFoundError(f"Gambar tidak bisa dibaca: {path}")

print("Original:", img.shape)

h, w = img.shape[:2]
lebar = 300
tinggi = int(h * (lebar / w))
resized = cv2.resize(img, (lebar, tinggi))

print("Resized:", resized.shape)

cv2.imshow("Original", img)
cv2.imshow("Resized", resized)
cv2.waitKey(0)
cv2.destroyAllWindows()