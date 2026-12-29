import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# read the image
img = cv2.imread("data/facetest.png")

# detect faces in the image
with open("data/face.tflite", "rb") as f:
    model = f.read()

options = vision.FaceDetectorOptions(
    base_options=python.BaseOptions(model_asset_buffer=model),
    min_detection_confidence=0.5,
)

with vision.FaceDetector.create_from_options(options) as face_detection:
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
    out = face_detection.detect(mp_image)

    print(out.detections)

# blur faces in the image
for detection in out.detections:
    box = detection.bounding_box
    x, y = max(box.origin_x, 0), max(box.origin_y, 0)
    w, h = box.width, box.height
    img[y:y+h, x:x+w] = cv2.blur(img[y:y+h, x:x+w], (15, 15))

# save image with blurred faces
cv2.imwrite("data/face_blur.png", img)
cv2.imshow("result", img)
cv2.waitKey(0)