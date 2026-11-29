# GEN 3 vision review: YOLO11 versus YOLO26 — 29 November 2026

**Author: Shanna, GEN 3 vision lead.** Product decisions: Amine Khettat.

This review records how the detection model for the Android app is being chosen: dataset, training recipe, evaluation method, results and remaining work. It is not a final model selection: no phone measurement has been made yet, and three candidates of the protocol remain to be trained.

## Decisions and direct answers

- **All candidates are retrained with one identical recipe**, as required by `03-Vision/GEN3-model-qualification-protocol.md`: image size 640, 150 epochs, early stop after 30 epochs without improvement, batch 16, seed 42, Ultralytics 8.4.82. The previous YOLO11 models used different settings (patience 5, first 10 layers frozen), so they are kept only as a reference.
- **The current dataset is kept unchanged during the comparison.** Its weaknesses (no test split, source images shared between training and validation) are documented here; any change is waiting for Amine's agreement.
- **YOLO11 nano retrained: finished.** It stopped by itself after 134 epochs, best epoch 104, about 3.4 hours of training.
- **YOLO26 small retrained: finished.** It stopped by itself after 141 epochs, best epoch 111, about 3.5 hours of training, resumed on a team member's Colab account after the first GPU quota ran out.
- **YOLO26 small is the best detector measured so far**: on the 397 validation images it finds 157 of 175 pedestrian reds, 64 of 82 pedestrian greens and 269 of 333 crossings, never announces a pedestrian red as green, and reaches mAP50-95 0.594 (0.549 for YOLO11 nano, 0.503 for the best previous model). It is about 2.3 times slower than YOLO11 nano on a server CPU.
- **Main safety finding: the retrained models announce more false pedestrian greens** at the usual 0.35 threshold: 8 images out of 397 for YOLO26 small and 12 for YOLO11 nano, against 4 for the best previous model.
- **A stricter threshold on the pedestrian green class alone reduces these false greens.** At 0.8, YOLO26 small keeps 52 of 82 greens with 1 false green left, on a pedestrian light that has no label; YOLO11 nano keeps 47 with none. These thresholds were tuned on the same images used for scoring and must be confirmed on an independent test set.
- **No model is selected yet.** The choice needs a phone latency test on the Pixel 7 and a maximum false green rate agreed with Amine.
- **Current order of preference for the project**, to be revised after the phone test:
  1. **YOLO26 small**, with a green threshold of 0.8 and the rule that a light detected both red and green is uncertain. Best detection, no pedestrian red announced green. Condition: it must meet the phone latency target.
  2. **YOLO11 nano**, with a green threshold of 0.8. Fallback if YOLO26 small is too slow: about 2.3 times faster, no false green at 0.8, but fewer lights found (47 of 82 greens kept).
  3. **Old YOLO11 small (v2)**, reference only. Trained with the old recipe, it must drop to 32 of 82 greens to reach zero false green.
  The other previous models (v0, v1, v3) score lower and are not candidates. YOLO26 nano, YOLO11 small and YOLO26 medium are not trained yet and are not ranked.
- **Next model to train: YOLO26 nano.** It is the likely replacement for YOLO26 small if the latter is too slow on the phone, and it compares versions 11 and 26 at equal size with YOLO11 nano.

## Reading order

1. [Dataset](01-dataset.md): source, licence, content and known weaknesses.
2. [Training](02-training.md): recipe, platforms and status of each run.
3. [Evaluation](03-evaluation.md): method and results for old and new models.
4. [Pedestrian green threshold](04-green-threshold.md): reducing false greens without retraining.
5. [Remaining work and owners](05-remaining-work.md).

## Machine-readable files

- [Evaluation on the 397 validation images](results/evaluation-397-valid.json), old and new models.
- [Green threshold search](results/green-threshold-397-valid.json).
- [YOLO11 nano training curves](results/training-yolo11n_gen3.csv), one line per epoch, and its [Ultralytics run files](results/yolo11n/): training settings, curves image and confusion matrices.
- [YOLO26 small training curves](results/training-yolo26s_gen3.csv), and its [Ultralytics run files](results/yolo26s/): training settings, curves image and confusion matrices.
- [Scripts](scripts/README.md): training recipe, evaluation and threshold search, so every figure can be reproduced.

## Location and branch

The root README assigns model work to `03-Vision/` on branch `CYCLOPE_GEN3_AndroidVision`. This review sits in its own subdirectory so that its results and scripts stay together. Model weights (`*.pt`) are stored with Git LFS, as declared in `.gitattributes`. The dataset itself is not copied here: it is about 777 MB and is published on Roboflow (see [Dataset](01-dataset.md)).

All latencies in this review were measured on a server CPU, not on the phone. They only rank the models between themselves.
