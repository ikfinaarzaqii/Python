import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

with open("data/face.tflite", "rb") as f:
    model = f.read()

options = vision.FaceDetectorOptions(
    base_options=python.BaseOptions(model_asset_buffer=model),
    min_detection_confidence=0.5,
)

cap = cv2.VideoCapture(0)

with vision.FaceDetector.create_from_options(options) as face_detection:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Kamera tidak terbaca")
            break

        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
        out = face_detection.detect(mp_image)

        for detection in out.detections:
            box = detection.bounding_box
            x1, y1 = max(box.origin_x, 0), max(box.origin_y, 0)
            x2, y2 = box.origin_x + box.width, box.origin_y + box.height
            wajah = frame[y1:y2, x1:x2]
            if wajah.size > 0:
                frame[y1:y2, x1:x2] = cv2.blur(wajah, (20, 35))  # tingkat blur

        cv2.imshow("webcam", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()