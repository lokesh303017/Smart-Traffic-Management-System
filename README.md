# AI Smart City Traffic Intelligence and Management System

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Tests](https://img.shields.io/badge/tests-12%20passing-brightgreen)](tests/)
[![Status](https://img.shields.io/badge/status-research%20prototype-blue)](#privacy-and-responsible-ai)

A modular Streamlit research application for recorded traffic video, imported measurements, historical analytics, and simulation-only traffic scenarios. It combines a role-aware dashboard, SQLite persistence, optional local computer vision, and exportable reports.

> **Safety boundary:** This is an academic/research prototype. It does not control real traffic signals, dispatch emergency services, establish legal violations, or confirm accidents. Incident and violation findings require qualified human review.

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Key Features](#key-features)
- [Application Screenshots](#application-screenshots)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Project Structure](#project-structure)
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Dependencies](#dependencies)
- [Dataset and Model Setup](#dataset-and-model-setup)
- [Environment Configuration](#environment-configuration)
- [Run the Application](#run-the-application)
- [Modules](#modules)
- [AI/ML Components](#aiml-components)
- [Database Design](#database-design)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Privacy and Responsible AI](#privacy-and-responsible-ai)
- [Limitations](#limitations)
- [Future Enhancements](#future-enhancements)
- [Author Information](#author-information)
- [License](#license)

## Project Overview

The platform provides a local command center for analyzing user-supplied recorded footage and datasets. Its single-page Streamlit interface has 32 sidebar views for dashboards, uploads, counts, density, simulations, reports, settings, and review workflows. Available results depend on supplied data and configured local model weights; empty states do not invent measurements.

## Objectives

- Make traffic analysis workflows accessible through a local Python application.
- Keep measured, user-entered, simulated, and unavailable results distinguishable.
- Provide role-aware access and SQLite persistence for accounts and analysis records.
- Offer optional, locally configured vehicle inference without automatically downloading models.
- Preserve human review and privacy boundaries for sensitive or safety-related outputs.

## Key Features

| Area | Implemented behavior |
|---|---|
| Dashboard | Counts saved analysis, camera, and review records; shows recent records and saved category totals. |
| Recorded video | Validates MP4/AVI/MOV uploads, probes metadata, and processes sampled frames when OpenCV, Ultralytics, and compatible weights are available. |
| Vehicle detection | Optional local YOLO inference for supported vehicle labels; model weights are not bundled. |
| Counting and density | Saves explicitly entered category counts; calculates density from supplied occupancy or detections through Python APIs. |
| Analytics | Historical-volume baseline forecast and Isolation Forest anomaly scoring with a local fallback. |
| Human review | Incident/violation workflows are candidates only; no automated confirmation or enforcement. |
| Simulators | Numeric signal-timing and route comparisons; no external controller or dispatch connection. |
| Camera and maps | Stores camera metadata and optional supplied coordinates; never infers GPS. |
| Exports | CSV, JSON, and PDF report generation. |
| Accounts | Scrypt password hashes, admin/analyst roles, user creation, login activity records, and a 60-minute UI session timeout. |
| Screenshots | Playwright capture script for existing views, with a capture status report. |

## Application Screenshots

Screenshots are actual 1920×1080 viewport captures of the running application. The complete capture list and per-page status are in [screenshots/screenshot_report.md](screenshots/screenshot_report.md).

### Executive Dashboard
![Executive dashboard](screenshots/01_dashboard.png)

### Recorded Traffic Monitoring
![Live traffic monitoring view](screenshots/02_live_traffic_monitoring.png)

### Vehicle Detection
![Vehicle detection view](screenshots/03_vehicle_detection.png)

### Vehicle Tracking
![Vehicle tracking view](screenshots/04_vehicle_tracking.png)

### Vehicle Counting
![Vehicle counting view](screenshots/05_vehicle_counting.png)

### Traffic Density
![Traffic density view](screenshots/06_traffic_density_analysis.png)

### Traffic Heatmap Import
![Traffic heatmap view](screenshots/07_traffic_heatmap.png)

### Incident Review
![Accident review view](screenshots/08_accident_detection.png)

### ANPR
![ANPR view](screenshots/09_anpr_module.png)

### Traffic Violations
![Traffic violation review view](screenshots/10_traffic_violations.png)

### Emergency Vehicle Detection
![Emergency vehicle view](screenshots/11_emergency_vehicle_detection.png)

### Traffic Prediction
![Traffic prediction view](screenshots/12_traffic_prediction.png)

### Analytics Dashboard
![Analytics dashboard](screenshots/13_analytics_dashboard.png)

### City Map
![City map view](screenshots/14_city_map.png)

### Signal Simulator
![Signal timing simulator](screenshots/15_signal_simulator.png)

### Digital Twin
![Traffic digital twin](screenshots/16_digital_twin.png)

### Reports
![Reports and exports](screenshots/17_reports.png)

### Settings
![System settings](screenshots/18_settings.png)

### About
![About project](screenshots/19_about.png)

## Technology Stack

- **Language/runtime:** Python 3.11+
- **UI:** Streamlit
- **Persistence:** SQLite and SQLAlchemy 2
- **Data/visualization:** Pandas, NumPy, Plotly
- **Analytics:** scikit-learn, with a local numeric fallback for anomaly scoring
- **Optional vision:** OpenCV, Ultralytics YOLO, PyTorch, EasyOCR
- **Testing/automation:** pytest, Playwright (optional)
- **Configuration:** python-dotenv, YAML configuration

## System Architecture

```text
Browser
  └── Streamlit app.py (authentication, navigation, page rendering)
        ├── src/ (detection, video, analytics, simulation, validation, reports)
        ├── src/authentication.py ── password hashing and roles
        └── src/database.py ──────── SQLAlchemy ── SQLite

Optional local inputs: recorded video, CSV data, licensed YOLO weights
Outputs: local database records, annotated video, CSV/JSON/PDF reports
```

The app loads `.env` settings in `src/settings.py`. Model-dependent processing is local and remains unavailable unless the optional packages and a compatible, licensed model file are provided.

## Project Structure

```text
.
├── app.py
├── assets/styles.css
├── config.yaml
├── data/
│   ├── samples/                 # Synthetic demo clips; not real camera footage
│   ├── uploads/                 # Runtime uploads (ignored by Git)
│   ├── processed/               # Runtime outputs (ignored by Git)
│   └── reports/                 # Generated reports (ignored by Git)
├── docs/
├── models/README.md             # Weight placement/licensing guidance
├── screenshots/                 # Captures of the running application
├── scripts/capture_screenshots.py
├── src/                         # Application modules
├── tests/
├── .env.example
├── requirements.txt
└── requirements-optional.txt
```

## System Requirements

- Windows, macOS, or Linux
- Python 3.11 or newer
- Internet access for initial package installation
- Optional: a supported GPU/CUDA installation for model inference
- Optional: locally supplied, licensed YOLO weights and appropriate video data

## Installation

From the project root, create and activate a virtual environment on Windows:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For optional computer vision and geospatial features, install selected extras:

```powershell
python -m pip install -r requirements-optional.txt
```

See [docs/INSTALLATION.md](docs/INSTALLATION.md) for additional platform notes.

## Dependencies

The core dependency list is maintained in [requirements.txt](requirements.txt). Large or specialized packages (OpenCV, Ultralytics, PyTorch, OCR, mapping, XGBoost, SHAP, Playwright) are separated in [requirements-optional.txt](requirements-optional.txt). Playwright's browser binaries are installed separately:

```powershell
python -m playwright install chromium
```

## Dataset and Model Setup

No datasets or model weights are included or downloaded automatically. The three files in `data/samples/` are synthetic animated examples for upload-format testing only; they are not recorded traffic or detector-accuracy test footage.

To enable YOLO video processing:

1. Install compatible optional OpenCV and Ultralytics dependencies.
2. Obtain weights whose license permits your intended use.
3. Place the file at `models/yolo-weights.pt`, or configure `TRAFFIC_MODEL_PATH`.
4. Start the app and use **Video Upload and Analysis** or **Vehicle Detection**.

Specialized ANPR, helmet/seatbelt, accident, and emergency models are not bundled. The interface describes those unavailable workflows rather than fabricating detection results.

## Environment Configuration

Copy the example and edit the local `.env` file:

```powershell
Copy-Item .env.example .env
notepad .env
```

Configure a unique administrator username and password with at least 12 characters. Do not commit `.env`, passwords, personal data, or actual plate data. Available settings include:

```dotenv
TRAFFIC_ADMIN_USERNAME=lokesh
TRAFFIC_ADMIN_PASSWORD=replace_with_a_unique_password_of_at_least_12_characters

| Variable | Purpose |
|---|---|
| `TRAFFIC_DATABASE_URL` | SQLAlchemy database URL; SQLite is the default. |
| `TRAFFIC_MODEL_PATH` | Optional local model weights path. |
| `TRAFFIC_UPLOAD_DIR` | Local upload destination. |
| `TRAFFIC_OUTPUT_DIR` | Processed media destination. |
| `TRAFFIC_REPORT_DIR` | Report destination. |
| `TRAFFIC_ADMIN_USERNAME` | First administrator account name. |
| `TRAFFIC_ADMIN_PASSWORD` | First administrator secret; 12+ characters. |

Paths supplied as relative paths resolve from the project root.

## Run the Application

```powershell
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501). Sign in with the administrator values in your local `.env`. Streamlit creates the database tables and provisions the configured administrator at startup. Stop the local server with `Ctrl+C`.

## Modules

| Module | Responsibility |
|---|---|
| `src/authentication.py` | Scrypt password hashing, authentication, user creation, admin provisioning. |
| `src/database.py` | SQLAlchemy models, SQLite setup, record operations, activity log. |
| `src/detector.py` | Optional YOLO model loading and supported vehicle detection. |
| `src/video_processor.py` | Video metadata probing and sampled-frame annotated output. |
| `src/tracker.py`, `src/vehicle_counter.py` | Centroid fallback tracking and category/unique-track count helpers. |
| `src/density_analyzer.py`, `src/speed_estimator.py` | Occupancy classification and calibrated speed helper. |
| `src/traffic_predictor.py`, `src/anomaly_detector.py` | Baseline forecast and anomaly score helpers. |
| `src/camera_manager.py`, `src/gis_manager.py` | Camera metadata and coordinate validation. |
| `src/signal_simulator.py`, `src/route_simulator.py`, `src/digital_twin.py` | Simulation-only numerical scenarios. |
| `src/report_generator.py` | CSV, JSON, and PDF generation. |
| `src/validators.py` | Upload extension, size, and filename validation. |

## Documentation

- [Installation](docs/INSTALLATION.md)
- [User guide](docs/USER_GUIDE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Model documentation](docs/MODEL_DOCUMENTATION.md)
- [Database schema](docs/DATABASE_SCHEMA.md)
- [Screenshot capture guide](docs/SCREENSHOTS.md)
- [Screenshot capture report](screenshots/screenshot_report.md)

## AI/ML Components

- **YOLO:** Optional local detector loaded from user-provided weights; no weights or accuracy claims ship with the project.
- **Tracking:** Centroid association helper is provided. Production-grade ByteTrack is not currently wired into the UI video pipeline.
- **Forecasting:** A transparent linear trend baseline from supplied values, not a trained forecasting model.
- **Anomaly scoring:** Isolation Forest for adequate input history, with a numeric fallback when unavailable.
- **Incident, ANPR, and violations:** Human-review placeholders or masking helpers; no specialized trained model is included.

Read [docs/MODEL_DOCUMENTATION.md](docs/MODEL_DOCUMENTATION.md) for details and limits.

## Database Design

SQLite contains `users`, `records`, and `activity_logs` tables. Camera metadata, counts, analysis sessions, and incident review data use the JSON payload in the general `records` table, differentiated by `kind`; these are not separate physical tables. See [docs/DATABASE_SCHEMA.md](docs/DATABASE_SCHEMA.md).

## Testing

Run the unit tests:

```powershell
python -m pytest
```

Compile Python modules:

```powershell
python -m compileall -q app.py src tests scripts
```

To capture current UI screenshots, keep the app running, install Playwright and its Chromium binary, then run:

```powershell
python -m pip install playwright
python -m playwright install chromium
python scripts/capture_screenshots.py
```

The script reads credentials from `.env` (or environment variables), checks the Streamlit health endpoint, visits available views, saves 1920×1080 viewport screenshots, writes a report, and does not stop the app.

## Troubleshooting

| Issue | Resolution |
|---|---|
| `python` not found | Install Python 3.11+, enable PATH, or use `py -3.11`. |
| Invalid/missing admin password | Set `TRAFFIC_ADMIN_PASSWORD` to at least 12 characters in `.env`, then restart. |
| Port 8501 occupied | Stop the other app or use `python -m streamlit run app.py --server.port 8502`. |
| Video upload shows unavailable metadata | Install optional OpenCV and verify the video can be opened locally. |
| YOLO weights unavailable | Add a licensed compatible weights file and verify `TRAFFIC_MODEL_PATH`. |
| Screenshot script cannot connect | Start Streamlit first; check `http://localhost:8501/_stcore/health`. |
| Playwright browser missing | Run `python -m playwright install chromium`. |

## Privacy and Responsible AI

- Keep credentials in `.env`; keep the file private and out of version control.
- Use only footage/data you are authorized to process.
- Protect or remove plate and other personal data before sharing outputs.
- Treat automated incident/violation output as unverified and require human review.
- GPS coordinates are shown only when supplied; no geolocation is invented.
- The project has no connection to real traffic controllers, enforcement, or dispatch services.

## Limitations

The project is a research prototype, not a validated production traffic system. Results depend on user-provided data and optional models. There is no bundled training dataset, specialized ANPR or safety model, calibrated camera setup, live camera ingestion, full ByteTrack integration, SUMO engine integration, or external traffic controller. Some navigation views are informative controls or data-entry screens rather than end-to-end trained AI workflows.

## Future Enhancements

- Integrate licensed and validated models with reproducible evaluation.
- Add configurable camera calibration and a complete tracker/counting video workflow.
- Expand typed persistence, audit controls, and retention enforcement.
- Add documented SUMO integration and richer road-network simulation.
- Add accessibility, localization, and responsive-device testing.

## Author Information

Author: **[lokesh kumar]**
Institution: **[guru nanak dev engineering college]**
Project type: Academic/research prototype

## License

No license is currently declared in this repository. All rights are reserved by default; add an explicit license only after confirming ownership and authorization for the code, assets, data, and model weights.
