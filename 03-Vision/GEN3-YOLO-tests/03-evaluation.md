# Evaluation

## Method

Script: [scripts/eval_models.py](scripts/eval_models.py). Raw results: [results/evaluation-397-valid.json](results/evaluation-397-valid.json).

- Images: the 397 validation images (no test set exists).
- Confidence threshold 0.35, as in the app. A detection counts as correct if its box overlaps the labelled box by at least 50 % (IoU ≥ 0.5) and has the right class.
- Safety indicators, in order of importance:
  1. **Images with a false pedestrian green**: the model says "pedestrian green" where there is none. This is the most dangerous error for a blind user.
  2. Pedestrian reds announced as green.
  3. Pedestrian reds, pedestrian greens and crossings found.
- mAP50 and mAP50-95: standard overall scores, all classes together.
- Median inference time per image on a server CPU (Intel Xeon 2.1 GHz), not on the phone.

## Results

Previous models (old recipe):

- **Old YOLO11 nano, 50 epochs (v0)**: reds 138/175, greens 58/82, crossings 244/333; reds announced green 1; images with false green 5; mAP50 0.706, mAP50-95 0.500; 95 ms.
- **Old YOLO11 nano (v1)**: reds 132, greens 55, crossings 215; reds announced green 3; false green images 5; mAP50 0.675, mAP50-95 0.446; 96 ms.
- **Old YOLO11 small (v2), best previous model**: reds 144, greens 62, crossings 246; reds announced green 1; false green images 4; mAP50 0.735, mAP50-95 0.503; 245 ms.
- **Old YOLO11 medium (v3)**: reds 140, greens 54, crossings 213; reds announced green 2; false green images 7; mAP50 0.730, mAP50-95 0.489; 696 ms.

GEN 3 models (common recipe):

- **YOLO11 nano, finished**: reds 147/175, greens 58/82, crossings 258/333; reds announced green 4; images with false green 12; mAP50 0.764, mAP50-95 0.549; about 85 to 91 ms.
- **YOLO26 small, finished**: reds 157/175, greens 64/82, crossings 269/333; reds announced green 0; images with false green 8; mAP50 0.792, mAP50-95 0.594; 204 ms.

Vehicle lights, found: old small v2 had 26/51 greens, 65/100 reds, 10/20 ambers; YOLO11 nano GEN 3 has 28, 73 and 11; YOLO26 small has 30, 76 and 10.

Untrained COCO models (class "traffic light", no colour, 428 lights): YOLO11 nano 49, YOLO26 nano 52, YOLO26 small 95, YOLO26 medium 105. This only shows that YOLO26 small and medium start from better light detection; colour must be learned by training.

## Interpretation

- The GEN 3 recipe improves detection: more reds and crossings found, mAP50-95 up from 0.503 to 0.549 for a nano model and to 0.594 for YOLO26 small.
- **YOLO26 small is ahead of YOLO11 nano on every detection indicator**, and it is the only model that never announces a pedestrian red as green. Its cost is speed: 204 ms against about 88 ms on the server CPU. Whether it fits the phone budget can only be decided on the Pixel 7.
- **False pedestrian greens rise from 4 images (old small) to 8 (YOLO26 small) and 12 (YOLO11 nano) out of 397.** At the 0.35 threshold, no GEN 3 model is acceptable for the app; see the green threshold.
- YOLO11 small has not been trained, so the comparison between versions 11 and 26 at equal size is still missing. Differences of a few images are within the noise of such a small validation set.
- All scores are optimistic (validation images also used to pick the best epoch, and 80 source photos shared with training).
