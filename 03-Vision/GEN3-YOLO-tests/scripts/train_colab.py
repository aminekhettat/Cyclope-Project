"""Training recipe used for the GEN 3 comparison (Google Colab, one GPU).

Run the cells in a Colab notebook with a GPU runtime. Dataset.zip must be in
Google Drive under MyDrive/cyclope/. Change only NAME between candidates, so
every model gets exactly the same recipe.
"""
# Cell 1: Drive, library, dataset
from google.colab import drive
drive.mount("/content/drive")
# !pip install ultralytics==8.4.82
# !unzip -q /content/drive/MyDrive/cyclope/Dataset.zip -d /content

# Cell 2: common recipe
from ultralytics import YOLO

NAME = "yolo11n"  # baseline; then yolo26s, yolo11s, yolo26n, yolo26m
RECIPE = dict(data="/content/Dataset/data.yaml", imgsz=640, batch=16,
              seed=42, project="/content/drive/MyDrive/cyclope/runs")

# Cell 3: one-epoch check (duration, 6 classes, GPU detected)
# YOLO(NAME + ".pt").train(epochs=1, name=NAME + "-check", **RECIPE)

# Cell 4: full training (stops early after 30 epochs without improvement)
YOLO(NAME + ".pt").train(epochs=150, patience=30, name=NAME, **RECIPE)

# After a disconnection: rerun cell 1, then
# YOLO(f"/content/drive/MyDrive/cyclope/runs/{NAME}/weights/last.pt").train(resume=True)
