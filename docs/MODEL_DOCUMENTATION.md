# Model and Analytics Documentation

## Bundled model assets

No trained model weights or datasets are included. `models/README.md` describes how to configure a properly licensed compatible weight file. Set `TRAFFIC_MODEL_PATH` or use the default `models/yolo-weights.pt`.

## Optional YOLO vehicle detection

`src.detector.ModelManager` lazily loads and caches an Ultralytics model. `detect_image` and recorded-video processing use local inference when OpenCV, Ultralytics, and compatible weights are available. COCO-like labels are normalized for car, bus, truck, motorcycle, and bicycle. Detection class coverage depends on the selected weights.

The video processor samples frames using the configured stride, plots model detections, and writes an annotated MP4. The UI stores the returned processing metadata; it does not claim tracking IDs from this pipeline.

## Other algorithms

| Component | Actual method | Interpretation |
|---|---|---|
| Tracking helper | Greedy centroid-to-centroid association with a maximum distance | Lightweight fallback, not ByteTrack and not integrated into video UI inference. |
| Density | Sum of detection box areas divided by a supplied frame area | Approximate occupancy; no road-region segmentation. |
| Forecast | Linear trend over recent numeric values | Baseline only; not a trained XGBoost/LSTM model. |
| Anomaly | scikit-learn Isolation Forest for sufficient input, or a numeric fallback | Scores require context and are not an incident determination. |
| Explainability | Descriptive deviation-based feature ranking | Not causal SHAP/model explainability. |
| ANPR | Plate text masking helper; no detector/OCR pipeline included | Demonstration helper only; specialized model not configured. |

## Licensing and evaluation

Check model and dataset licenses independently. Evaluate on representative, consented, labeled footage before any research claim. This repository reports no measured accuracy, latency benchmark, or safety certification.
