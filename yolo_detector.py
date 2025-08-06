# yolo_detector.py
from ultralytics import YOLO
import cv2
import os
from collections import Counter

# Load YOLOv5 model
model = YOLO('yolov5su.pt')  # lightweight version

def detect_objects(image_path):
    results = model(image_path)
    names = model.names  # class names

    detected_classes = []
    for r in results:
        for c in r.boxes.cls:
            detected_classes.append(names[int(c)])

    # Count occurrences
    class_counts = Counter(detected_classes)
    output = [f"{v} {k if v == 1 else k + 's'}" for k, v in class_counts.items()]
    return output

if __name__ == "__main__":
    image_path = "data/images/sample.jpg"

    if not os.path.exists(image_path):
        print(f"❌ Image not found at {image_path}")
    else:
        print("✅ Image found. Running detection...")
        output = detect_objects(image_path)
        print("Detected Objects:", output)
