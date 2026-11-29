# Training

## Common recipe

Every candidate is trained with [scripts/train_colab.py](scripts/train_colab.py); only the model name changes.

- Pretrained COCO weights as starting point (`yolo11n.pt`, `yolo26s.pt`, ...).
- `imgsz=640`, `epochs=150`, `patience=30`, `batch=16`, `seed=42`.
- Ultralytics 8.4.82, the version pinned by the Android export script.
- Other settings left at Ultralytics defaults (optimizer `auto`, mixed precision on, no frozen layers).
- Outputs written to Google Drive, so that a disconnected session can resume from `last.pt`.

Previous models, for reference only: four YOLO11 runs (nano 50 epochs, nano, small, medium) with `patience=5` and `freeze=10`. They stopped after 50, 28, 32 and 17 epochs.

## Platform

- **Google Colab, free tier, one GPU.** The GPU model is not recorded in the checkpoints. Sessions need the computer to stay on with the tab open, last at most about 12 hours, and stop when the GPU quota is used.
- **Kaggle** (runs with the browser closed) was tried, but the GPU queue did not move during the night and morning of 29 November.
- **Lightning AI** is a possible free alternative, not tried.

Measured speed on Colab: about 92 s per epoch for YOLO11 nano and 90 to 127 s per epoch for YOLO26 small. The free GPU quota of one account ran out after 42 epochs of YOLO26 small; the run was resumed from `last.pt` on a team member's account, with the same shared Drive folder and the same recipe.

## Status of each run

- **YOLO11 nano (baseline): finished.** Early stop after 134 epochs; best epoch 104; 3.4 hours. Validation during training: precision 0.918, recall 0.686, mAP50 0.765, mAP50-95 0.550. Curves: [training-yolo11n_gen3.csv](results/training-yolo11n_gen3.csv); Ultralytics files in [results/yolo11n](results/yolo11n/).
- **YOLO26 small (main candidate): finished.** Early stop after 141 epochs; best epoch 111; 3.5 hours. Validation during training: precision 0.923, recall 0.679, mAP50 0.784, mAP50-95 0.588. Curves: [training-yolo26s_gen3.csv](results/training-yolo26s_gen3.csv); Ultralytics files in [results/yolo26s](results/yolo26s/).
- **YOLO11 small**: not started. Compares 11 and 26 at equal size.
- **YOLO26 nano and YOLO26 medium**: not started. Required by the qualification protocol; nano becomes important if YOLO26 small is too slow on the phone.

## Files to keep for each finished run

Store in `03-Vision/` (weights with Git LFS): `best.pt` only (not `last.pt`, which also contains optimizer state and is useful only to resume), `args.yaml`, `results.csv`, `results.png` and the confusion matrix, all produced by Ultralytics in the run folder.
