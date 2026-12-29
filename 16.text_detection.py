import cv2
import easyocr

img = cv2.imread("data/teks.png")

reader = easyocr.Reader(['en'], gpu=False)  # tambahkan 'id' untuk bahasa Indonesia
hasil = reader.readtext(img)

for bbox, teks, skor in hasil:
    if skor > 0.3:  # abaikan yang kurang yakin
        x1, y1 = int(bbox[0][0]), int(bbox[0][1])  # kiri atas
        x2, y2 = int(bbox[2][0]), int(bbox[2][1])  # kanan bawah

        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, teks, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        print(teks, round(float(skor), 2))

cv2.imshow("hasil", img)
cv2.waitKey(0)
cv2.destroyAllWindows()