# Scripts

- `train_colab.py`: the training recipe, identical for every candidate.
- `eval_models.py`: scores trained models on the 397 validation images (mAP, objects found per class, false pedestrian greens, median inference time).
- `green_threshold.py`: tests stricter thresholds for the pedestrian green class only. Keep it next to `eval_models.py`, which it imports.

Evaluation environment used for the results: Python 3.13, Ultralytics 8.4.220, server CPU (Intel Xeon 2.1 GHz). Training used Ultralytics 8.4.82 on Colab.

Example:

```bash
pip install ultralytics
python eval_models.py Dataset/valid evaluation.json yolo11n_gen3.pt yolo26s_gen3.pt
python green_threshold.py Dataset/valid green.json yolo11n_gen3.pt yolo26s_gen3.pt
```
