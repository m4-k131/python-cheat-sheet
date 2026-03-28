import cv2
import numpy as np
from PIL import Image


image_path = "in.png"
out_path = "out.png"


# --- OpenCV read / write / color ---
image_bgr = cv2.imread(image_path)
if image_bgr is None:
    image_bgr = np.zeros((64, 64, 3), dtype=np.uint8)
img_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
img_lab = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2LAB)
# cv2.imwrite(out_path, image_bgr)


# --- Dynamic colorspace name ---
colorspace = "rgb"
image_for_cs = cv2.cvtColor(image_bgr, getattr(cv2, "COLOR_BGR2" + colorspace.upper()))


# --- Convex polygon mask (normalized coords -> pixels) ---
h, w = image_bgr.shape[:2]
coords_norm = np.array([[0.1, 0.1], [0.9, 0.1], [0.5, 0.9]], dtype=np.float64)
pts = (coords_norm * np.array([w, h], dtype=np.float64)).astype(np.int32)
roi_mask = np.zeros((h, w), dtype=np.uint8)
roi_mask = cv2.fillConvexPoly(roi_mask, pts, color=1)


# --- Encode JPEG to bytes ---
_, encoded = cv2.imencode(".jpg", image_bgr)
image_bytes: bytes = encoded.tobytes()


# --- Video frames ---
video_path = "in.mp4"
cap = cv2.VideoCapture(video_path)
frame_id = 0
while cap.isOpened():
    ok, frame = cap.read()
    if not ok:
        break
    frame_id += 1
cap.release()


# --- PIL resize / numpy round-trip ---
pil_img = Image.fromarray(img_rgb)
pil_small = pil_img.resize((256, 256), Image.Resampling.LANCZOS)
arr = np.asarray(pil_small)
pil_back = Image.fromarray(arr)
# pil_back.save("pil_out.png")
