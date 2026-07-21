Medical Image Annotation & Object Detection Pipeline
Overview

This project demonstrates a complete computer vision workflow for medical image annotation and dataset preparation using pediatric chest X-ray images.

The objective was to create high-quality annotations suitable for object detection and deep learning workflows.

Technologies:
Python
OpenCV
CVAT
YOLO Annotation Format
YOLOv8 (Ultralytics)
Computer Vision


Project Workflow:
Downloaded pediatric chest X-ray images.
Selected representative Normal and Pneumonia cases.
Annotated pneumonia regions using CVAT.
Exported annotations in YOLO format.
Performed annotation quality assurance.
Organized training and validation datasets.
Developed Python scripts to visualize bounding boxes.
Prepared the dataset for YOLOv8 object detection training.

Dataset

This project uses pediatric chest X-ray images from a publicly available dataset.

To reproduce this project:

1. Download the dataset from Kaggle.
2. Create the following structure:

dataset/
    images/
        train/
        val/

    labels/
        train/
        val/

Skills Demonstrated:
Medical Image Annotation
Annotation Quality Assurance
Computer Vision
YOLO Dataset Preparation
Python Programming
OpenCV
Deep Learning Workflow


Future Improvements:
Increase dataset size
Improve annotation consistency
Train using GPU
Evaluate detection accuracy
Extend to multi-class detection