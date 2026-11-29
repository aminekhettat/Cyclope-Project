"""Evaluate trained Cyclope YOLO models on the team's validation images.

Usage:
    python eval_models.py VALID_DIR OUTPUT.json model1.pt [model2.pt ...]

VALID_DIR must contain images/*.jpg and labels/*.txt (YOLO format).
For each model it reports mAP50 and mAP50-95 (Ultralytics validation), then,
at confidence 0.35 and IoU >= 0.5:
  - objects found per class (recall counts),
  - pedestrian red lights announced as pedestrian green,
  - images containing at least one false pedestrian green,
  - median inference time per image (ms) on the machine running the script.
"""
import json
import sys
from pathlib import Path

import yaml
from ultralytics import YOLO

NAMES = ["greenlight", "greenlight_car", "redlight", "redlight_car", "yellowlight_car", "zebracrossing"]
CONF = 0.35


def iou(a, b):
    inter = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter + 1e-12)


def ground_truth(valid, stem):
    """Read one label file; polygons are converted to their bounding box."""
    boxes = []
    for line in (valid / "labels" / (stem + ".txt")).read_text().split("\n"):
        v = line.split()
        if not v:
            continue
        if len(v) > 5:
            xs, ys = list(map(float, v[1::2])), list(map(float, v[2::2]))
            boxes.append((int(v[0]), (min(xs), min(ys), max(xs), max(ys))))
        else:
            x, y, w, h = map(float, v[1:])
            boxes.append((int(v[0]), (x - w / 2, y - h / 2, x + w / 2, y + h / 2)))
    return boxes


def main():
    valid, output = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
    images = sorted((valid / "images").glob("*.jpg"))
    data = Path("data_valid.yaml").resolve()
    data.write_text(yaml.safe_dump({"train": str(valid / "images"), "val": str(valid / "images"), "names": NAMES}))
    report = {}
    for weights in sys.argv[3:]:
        model = YOLO(weights)
        assert [model.names[k] for k in range(6)] == NAMES, model.names
        m = model.val(data=str(data), imgsz=640, device="cpu", batch=8, plots=False, verbose=False)
        total, found, red_as_green, false_green_images, times = [0] * 6, [0] * 6, 0, 0, []
        for r in model.predict(str(valid / "images"), conf=CONF, imgsz=640, device="cpu", stream=True, verbose=False):
            gt = ground_truth(valid, Path(r.path).stem)
            for c, _ in gt:
                total[c] += 1
            free, false_green = list(range(len(gt))), False
            times.append(r.speed["inference"])
            dets = sorted(zip(r.boxes.cls.int().tolist(), r.boxes.conf.tolist(), r.boxes.xyxyn.tolist()), key=lambda d: -d[1])
            for c, _, box in dets:
                best = max(free, key=lambda k: iou(box, gt[k][1]), default=None)
                if best is not None and iou(box, gt[best][1]) >= 0.5:
                    free.remove(best)
                    true = gt[best][0]
                    found[c] += true == c
                    red_as_green += c == 0 and true == 2
                    false_green |= c == 0 and true != 0
                elif c == 0:
                    false_green = True
            false_green_images += false_green
        name = Path(weights).stem
        report[name] = {
            "mAP50": round(float(m.box.map50), 3),
            "mAP50_95": round(float(m.box.map), 3),
            "found": {NAMES[k]: [found[k], total[k]] for k in range(6)},
            "pedestrian_red_announced_green": [red_as_green, total[2]],
            "images_with_false_pedestrian_green": [false_green_images, len(images)],
            "median_inference_ms": round(sorted(times)[len(times) // 2]),
        }
        print(name, json.dumps(report[name]), flush=True)
    output.write_text(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
