# Remaining work, decisions and owners

This is an intermediate review, not a model release. Each item lists its owner and the evidence required.

1. **Fix the missing label in `data21_png`.** Owner: vision team. Decide the state of that pedestrian light, then check a sample of other side views.
2. **Train the other candidates with the same recipe.** Owner: Shanna, possibly with team members' GPU quotas. Order: **YOLO26 nano** first (speed fallback for YOLO26 small, and nano-to-nano comparison with YOLO11), then YOLO11 small, then YOLO26 medium, which is probably too slow for the phone (403 ms against 149 ms for YOLO26 small in the app's TFLite format on a server CPU, not measured on the phone).
3. **Decide the maximum acceptable false pedestrian green rate.** Owner: Amine Khettat. Needed before any model or threshold can be accepted.
4. **Decide on dataset changes.** Owner: Amine Khettat, implementation by Shanna. Split by source photo, create a test set used only once, possibly add pedestrian light images (Ampel-Pilot) and a pedestrian amber class.
5. **Confirm the green threshold on a test set.** Owner: Shanna. Same script, test images never used for training or for choosing the threshold.
6. **Measure on the Pixel 7.** Owner: Shanna. Measure p95 latency (protocol target ≤ 66 ms per frame), battery, heat and memory at about 5 frames per second.
   - **Now, without new training:** the VisionLab APK already contains `yolo26n`, `yolo26s` and `yolo26m` in TFLite float16. They are not trained on the six Cyclope classes, but they share the same architecture and input size, so their latency should be close to that of the trained models. This gives an early answer on whether YOLO26 small fits the budget. Assumption to confirm after export.
   - **Then:** export the trained candidates to TFLite float16 and repeat the measurement.
7. **Adapt the Android app to the six custom classes.** Owner: Android vision team. `YoloParser.kt` currently expects COCO class names; add the class list, the per-class green threshold, multi-frame confirmation and the rule that a light detected both red and green is uncertain, with KDoc and TalkBack checks.
8. **Licence check for commercial use.** Owner: Amine Khettat. Ultralytics YOLO is AGPL-3.0; the dataset is CC BY 4.0 and needs attribution.
9. **Check the labels.** Owner: vision team. Review a sample of validation labels by hand, especially pedestrian greens and reds; one unlabelled pedestrian light has already been found.

No phone test, test-set evaluation or label audit has been done in this review.
