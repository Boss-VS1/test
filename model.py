import base64
import numpy as np
import cv2


def decode_image(image_data: str):
    try:
        if not image_data:
            return None

        # for temporary testing from Swagger/docs
        if image_data == "test":
            return "test"

        # handles strings like: data:image/jpeg;base64,xxxx
        if "," in image_data:
            image_data = image_data.split(",")[1]

        image_bytes = base64.b64decode(image_data)
        np_arr = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        return image
    except Exception as e:
        print("❌ Image decode error:", e)
        return None


def detect_fire(image):
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    lower_fire = np.array([0, 120, 200])
    upper_fire = np.array([35, 255, 255])

    mask = cv2.inRange(hsv, lower_fire, upper_fire)

    fire_pixels = cv2.countNonZero(mask)
    total_pixels = image.shape[0] * image.shape[1]

    if total_pixels == 0:
        return 0

    return fire_pixels / total_pixels


def analyze_image(image_data: str):
    image = decode_image(image_data)

    # temporary testing mode
    if image == "test":
        return {
            "status": "fire",
            "confidence": 0.95,
            "message": "Fire detected"
        }

    if image is None:
        return {
            "status": "unknown",
            "confidence": 0.0,
            "message": "Invalid image"
        }

    fire_ratio = detect_fire(image)

    if fire_ratio > 0.15:
        return {
            "status": "fire",
            "confidence": round(min(fire_ratio * 3, 1.0), 2),
            "message": "Fire detected"
        }

    elif fire_ratio > 0.05:
        return {
            "status": "smoke",
            "confidence": round(min(fire_ratio * 2, 1.0), 2),
            "message": "Possible smoke detected"
        }

    else:
        return {
            "status": "safe",
            "confidence": 0.95,
            "message": "No danger detected"
        }