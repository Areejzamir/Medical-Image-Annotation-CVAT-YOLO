from ultralytics import YOLO
import os

# Get project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

data_yaml = os.path.join(PROJECT_DIR, "data.yaml")

model = YOLO("yolov8n.pt")

model.train(
    data=data_yaml,
    epochs=20,
    imgsz=640,
    batch=4,
    name="pneumonia_detector"
)