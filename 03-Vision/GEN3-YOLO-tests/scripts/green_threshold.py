"""Find the confidence threshold for the pedestrian green light (class 0).

Usage:
    python green_threshold.py VALID_DIR OUTPUT.json model1.pt [model2.pt ...]

Every other class keeps the 0.35 threshold; only "greenlight" is raised.
For each threshold it reports the pedestrian greens found (IoU >= 0.5),
the images with at least one false pedestrian green and the pedestrian reds
announced as green. Pick the lowest threshold that meets the accepted false
green limit, then confirm it on a test set never used for this choice.
"""
import json
import sys
from pathlib import Path

from ultralytics import YOLO
from eval_models import ground_truth, iou

THRESHOLDS = [0.35, 0.5, 0.6, 0.7, 0.8, 0.85]


def main():
    valid, output = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
    report = {}
    for weights in sys.argv[3:]:
        preds = []
        for r in YOLO(weights).predict(str(valid / "images"), conf=0.25, imgsz=640, device="cpu", stream=True, verbose=False):
            dets = sorted(zip(r.boxes.conf.tolist(), r.boxes.cls.int().tolist(), r.boxes.xyxyn.tolist()), reverse=True)
            preds.append((ground_truth(valid, Path(r.path).stem), dets))
        total_green = sum(c == 0 for gt, _ in preds for c, _ in gt)
        rows = []
        for t in THRESHOLDS:
            good = false_images = red_as_green = 0
            for gt, dets in preds:
                free, false_green = list(range(len(gt))), False
                for p, c, box in dets:
                    if p < (t if c == 0 else 0.35):
                        continue
                    k = max(free, key=lambda k: iou(box, gt[k][1]), default=None)
                    if k is not None and iou(box, gt[k][1]) >= 0.5:
                        free.remove(k)
                        if c == 0:
                            good += gt[k][0] == 0
                            false_green |= gt[k][0] != 0
                            red_as_green += gt[k][0] == 2
                    elif c == 0:
                        false_green = True
                false_images += false_green
            rows.append({"green_threshold": t, "greens_found": [good, total_green],
                         "images_with_false_green": [false_images, len(preds)], "red_announced_green": red_as_green})
            print(Path(weights).stem, rows[-1], flush=True)
        report[Path(weights).stem] = rows
    output.write_text(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
