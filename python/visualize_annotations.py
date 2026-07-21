import os
import cv2

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

images_folder = os.path.join(PROJECT_DIR, "dataset", "images")
labels_folder = os.path.join(PROJECT_DIR, "dataset", "labels")
results_folder = os.path.join(PROJECT_DIR, "results")

os.makedirs(results_folder, exist_ok=True)

for image_name in os.listdir(images_folder):

    if not image_name.lower().endswith(".jpeg"):
        continue

    image_path = os.path.join(images_folder, image_name)

    label_name = image_name.replace(".jpeg", ".txt")
    label_path = os.path.join(labels_folder, label_name)

    img = cv2.imread(image_path)

    h, w = img.shape[:2]

    if os.path.exists(label_path):

        with open(label_path, "r") as f:

            for line in f:

                cls, xc, yc, bw, bh = map(float, line.split())

                x1 = int((xc - bw / 2) * w)
                y1 = int((yc - bh / 2) * h)
                x2 = int((xc + bw / 2) * w)
                y2 = int((yc + bh / 2) * h)

                cv2.rectangle(img, (x1, y1), (x2, y2), (0,255,0), 2)

                cv2.putText(
                    img,
                    "Pneumonia",
                    (x1, y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0,255,0),
                    2
                )

    output_path = os.path.join(results_folder, image_name)

    cv2.imwrite(output_path, img)

print("Done!")
print("Annotated images saved in:", results_folder)