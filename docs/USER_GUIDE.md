# User Guide

## Sign in

Start the application and sign in with administrator credentials configured in `.env`. Administrators can create analyst and administrator accounts under **User Management**. The browser session expires after 60 minutes.

## Sidebar views

| View | Use |
|---|---|
| Executive Dashboard / City Traffic Command Center | Review record totals, recent records, and available saved vehicle counts. |
| Video Upload and Analysis / Vehicle Detection / Live Traffic Monitoring | Upload a recorded MP4, AVI, or MOV file, inspect metadata, and run optional local YOLO processing when weights exist. These are recorded-file flows, not a live feed. |
| Vehicle Counting | Save manually supplied comma-separated category counts. |
| Traffic Density | Classify a supplied road occupancy ratio. |
| Traffic Heatmaps | Upload CSV data with `x`, `y`, and `intensity` columns. |
| Speed Estimation | Use calibrated distance/time inputs; no result is available without calibration. |
| Accident Detection / Traffic Violation Analytics | Create or inspect review-only candidate workflows; no decision or penalty is issued. |
| Traffic Prediction | Generate a local trend baseline from entered historical values. |
| Traffic Anomaly Detection | Score entered values using Isolation Forest or a local fallback. |
| Signal Timing Simulator / Traffic Digital Twin / Emergency Route Simulator | Explore numerical simulation scenarios only. |
| GIS Traffic Map / Multi-Camera Management | Supply and view camera metadata and optional coordinates. Locations are never inferred. |
| Pollution / Weather / Public Transport | Import measured CSV data for inspection and basic numeric visualization. |
| Reports and Exports | Generate CSV, JSON, or PDF output. |
| Analysis History | Filter persisted generic records by kind. |
| Model Performance | Check configured model file availability; no accuracy is fabricated. |
| System Settings / About Project | Review local paths and project scope. |

## Video workflow

1. Select **Video Upload and Analysis**.
2. Upload an authorized recorded MP4, AVI, or MOV.
3. Check duration, frame count, dimensions, and frame rate.
4. If a compatible licensed model is configured, adjust confidence and sampling stride and process.
5. Download the annotated output and review model detections critically.

Without weights, video metadata remains available and inference is clearly reported unavailable.

## Synthetic sample videos

`data/samples/traffic_demo.mp4`, `.avi`, and `.mov` are synthetic animated examples for upload-format testing. They are not traffic recordings and should not be used to claim model accuracy.

## Data privacy

Only upload data you are authorized to process. Avoid sharing raw plate data or personal information. The project is local-first and has no built-in external image/model API.
