# Pedestrian green threshold

## Principle

Each detection has a confidence score between 0 and 1. Instead of accepting a pedestrian green at 0.35 like the other classes, the app can require a higher score **for the pedestrian green class only**. Missing a green makes the user wait; announcing a false green can put the user in danger. A stricter green threshold accepts the first error to reduce the second. No retraining is needed.

Script: [scripts/green_threshold.py](scripts/green_threshold.py). Raw results: [results/green-threshold-397-valid.json](results/green-threshold-397-valid.json). Same images and matching rule as the evaluation; other classes stay at 0.35.

## Results

Pedestrian greens found out of 82, then images with a false pedestrian green out of 397.

YOLO26 small:

- 0.35: 64 greens, 8 false.
- 0.5: 62 greens, 6 false.
- 0.6: 61 greens, 4 false.
- 0.7: 58 greens, 4 false.
- 0.8: 52 greens, 1 false.
- 0.85: 26 greens, **0 false**.

YOLO11 nano GEN 3:

- 0.35: 58 greens, 12 false.
- 0.5: 56 greens, 7 false.
- 0.6: 54 greens, 5 false.
- 0.7: 51 greens, 1 false.
- 0.8: 47 greens, **0 false**.
- 0.85: 19 greens, 0 false.

Old YOLO11 small v2:

- 0.35: 62 greens, 4 false.
- 0.5 and 0.6: 59 greens, 3 false.
- 0.7: 55 greens, 2 false.
- 0.8: 32 greens, **0 false**.
- 0.85: 3 greens, 0 false.

## What the remaining false greens are

Checked image by image at threshold 0.7 and above:

- YOLO26 small at 0.7, 4 images: twice the same vehicle green light (two augmented copies of one photo), once a box poorly placed on a real pedestrian green (overlap 0.27, so counted as an error although the light is green), and once a pedestrian light seen from the side that has **no label** in the dataset.
- YOLO26 small at 0.8, 1 image: only that unlabelled pedestrian light (`data21_png`). The light looks unlit, and the model also detects a pedestrian red at 0.74 on the same spot. It may be a missing label rather than a model error, but announcing green there would be wrong.
- YOLO11 nano at 0.7, 1 image: a real pedestrian red announced green, which is the most dangerous case.

## Interpretation and limits

- On zero false green, YOLO11 nano at 0.8 keeps 47 of 82 greens; YOLO26 small needs 0.85 and keeps only 26. At 0.8, YOLO26 small keeps 52 greens and its only false green is the unlabelled light described above.
- A simple app rule would remove that last case: **never announce green when a red is detected on the same light**. It is suggested by one image only and has not been measured on the whole set.
- The old small model loses far more greens (32 kept) to reach zero false green.
- "Zero false green" here means zero on 397 images, not zero risk. The thresholds were chosen on the same images used for scoring; they must be confirmed on an independent test set and on real phone video.
- Missed greens should be partly recovered by the next frames: at about 5 frames per second, a green visible for several seconds is seen many times.
- Recommended next protections: announce green only after several consecutive frames agree, never let a single uncertain frame switch from red to green, and treat a light detected both red and green as uncertain. These are app-side rules, documented in KDoc when implemented.
