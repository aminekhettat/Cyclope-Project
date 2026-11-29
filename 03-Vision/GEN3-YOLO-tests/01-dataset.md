# Dataset

## Source and licence

- File: `Dataset.zip` (about 777 MB), provided to the GEN 3 vision lead.
- Origin declared in its information file: Roboflow project `traffic-hzr3j`, version 1, https://universe.roboflow.com/traffic-olffk/traffic-hzr3j/dataset/1, licence CC BY 4.0. The publisher is described only as "a Roboflow user"; attribution must be kept.
- The previous YOLO11 models point to `C:/Users/esteb/Desktop/Dataset/data.yaml`, on a former student's computer. The name matches, but it cannot be proven that its content is identical. `03-Vision/trainv11.py` points to another folder, `AugmentedDataset`.
- Branch `vision/data_augmentation` holds a different `03-Vision/Dataset.zip` (about 47 MB, Git LFS). It was not opened for this review.

## Content

Six classes:

- 0 `greenlight`: pedestrian green light.
- 1 `greenlight_car`: vehicle green light.
- 2 `redlight`: pedestrian red light.
- 3 `redlight_car`: vehicle red light.
- 4 `yellowlight_car`: vehicle amber light.
- 5 `zebracrossing`: pedestrian crossing.

Splits:

- Training: 4,824 images, coming from about 1,338 source photos multiplied by augmentation.
- Validation: 397 images from 367 source photos, 761 labelled objects: 82 pedestrian greens, 51 vehicle greens, 175 pedestrian reds, 100 vehicle reds, 20 vehicle ambers, 333 crossings.
- Test: none.

## Known weaknesses

- **No independent test set.** All scores in this review are on the validation images, which also decide the best epoch during training. They are therefore optimistic.
- **Leakage between training and validation:** 80 of the 367 validation source photos also appear, augmented, in the training set.
- **Few examples for some classes:** only 123 vehicle amber objects in training and 20 in validation; 82 pedestrian greens in validation, so one error changes the rate by more than one point.
- **No pedestrian amber or flashing state.** The app cannot announce it.
- **Images stretched to 640 × 640** by Roboflow, while the app uses letterbox (aspect ratio kept). This preprocessing difference should be tested on phone images.
- **Labels not checked by hand** for this review.

## Proposed changes, waiting for agreement

Split by source photo so that no photo is in two splits, create a test set used only once at the end, and add pedestrian light images from open datasets (for example Ampel-Pilot, MIT licence, about 3,700 German pedestrian light images). These change the dataset, so they are not applied during the current comparison.
