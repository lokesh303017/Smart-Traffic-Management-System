# AI Smart City Traffic Intelligence and Management System

**A local-first Streamlit research platform for recorded traffic video, imported measurements, and simulation-only traffic analysis.**

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Research prototype](https://img.shields.io/badge/Scope-Research%20prototype-3568A8)](#22-privacy-and-responsible-ai)

> **Safety notice:** This is an academic/research prototype. It does not control traffic signals, dispatch emergency services, establish legal violations, or confirm accidents. Outputs relating to incidents or violations require human review.

## Table of Contents

1. [Project Introduction](#1-project-introduction)
2. [Project Overview](#2-project-overview)
3. [Project Objectives](#3-project-objectives)
4. [Key Features](#4-key-features)
5. [Application Screenshots](#5-application-screenshots)
6. [Technology Stack](#6-technology-stack)
7. [AI/ML Technologies](#7-aiml-technologies)
8. [System Architecture](#8-system-architecture)
9. [Project Workflow](#9-project-workflow)
10. [Complete Project Structure](#10-complete-project-structure)
11. [System Requirements](#11-system-requirements)
12. [Installation Guide](#12-installation-guide)
13. [Virtual Environment Setup](#13-virtual-environment-setup)
14. [Dependency Installation](#14-dependency-installation)
15. [Dataset and Model Setup](#15-dataset-and-model-setup)
16. [Environment Variables](#16-environment-variables)
17. [How to Run the Application](#17-how-to-run-the-application)
18. [Application Modules Explained](#18-application-modules-explained)
19. [Database Information](#19-database-information)
20. [Testing Instructions](#20-testing-instructions)
21. [Troubleshooting](#21-troubleshooting)
22. [Privacy and Responsible AI](#22-privacy-and-responsible-ai)
23. [Limitations](#23-limitations)
24. [Future Enhancements](#24-future-enhancements)
25. [Contributing Guidelines](#25-contributing-guidelines)
26. [Author Information](#26-author-information)
27. [License](#27-license)

## 1. Project Introduction

The **AI Smart City Traffic Intelligence and Management System** is a modular Python application for exploring traffic analytics workflows in a controlled research setting. It provides a Streamlit command center, local data persistence, recorded-video upload and optional vehicle inference, basic forecasting and anomaly scoring, and simulation-oriented views.

The application distinguishes measured or user-supplied data from simulations and unavailable capabilities. It does not claim that a model is configured when weights are missing, and it does not report fabricated model accuracy.

## 2. Project Overview

The application entry point is `app.py`. After sign-in, a single Streamlit interface presents 32 sidebar views for dashboards, recorded-video analysis, data entry, camera metadata, analytics, simulations, reports, and account management.

Core dashboard, persistence, forecasting, anomaly scoring, and simulation helpers can run without model weights. Optional computer-vision processing requires OpenCV, Ultralytics, and a compatible locally configured model. No model or dataset is bundled or downloaded automatically.

## 3. Project Objectives

- Provide a local interface for recorded traffic footage and imported traffic measurements.
- Keep imported, manually supplied, simulated, and unavailable results clear to users.
- Store accounts and evolving analysis records in SQLite through SQLAlchemy.
- Support optional local vehicle detection without automatically downloading model files.
- Provide CSV, JSON, and PDF exports for locally available data.
- Preserve privacy, safety, and human-review boundaries in research workflows.

## 4. Key Features

| Area | Implemented behavior |
|---|---|
| Executive dashboard | Shows analysis, camera, review-event, and model-availability KPIs; lists recent records and saved category totals. |
| Recorded video | Accepts MP4, AVI, and MOV uploads, probes metadata, and optionally processes sampled frames with configured YOLO weights. |
| Vehicle detection | Optional local Ultralytics inference for vehicle classes supported by the selected weights. |
| Vehicle counts | Saves category counts explicitly entered by the user. |
| Traffic density | UI classifies a supplied occupancy ratio; a Python helper can estimate box-area occupancy from detections. |
| Heatmap data | Builds a density heatmap from an imported CSV with `x`, `y`, and `intensity` columns. |
| Forecasting and anomaly scoring | Uses a simple linear trend forecast and Isolation Forest where available, with a numeric fallback. |
| Camera and coordinates | Saves camera labels, sources, and optional coordinates supplied by the user. |
| Review and privacy utilities | Incident/review records and plate-text masking utilities; no specialized incident or plate recognition model is included. |
| Simulations | Numeric signal-timing, route-comparison, and digital-twin examples; no real controller or dispatch connection. |
| Reports and history | Local CSV, JSON, PDF generation and filtered history of persisted record kinds. |
| User accounts | Scrypt password hashing, admin/analyst roles, user creation, activity logging, and a 60-minute UI session timeout. |

Several views are informative or data-entry screens rather than end-to-end trained AI workflows. See [Limitations](#23-limitations) and the [User Guide](docs/USER_GUIDE.md).

## 5. Application Screenshots

These are screenshots of the running application captured at a 1920×1080 browser viewport. See the [capture report](screenshots/screenshot_report.md) for all page names and statuses.

### Dashboards

#### Executive Dashboard
![Executive dashboard](screenshots/01_dashboard.png)

#### City Traffic Command Center / Analytics Dashboard
![City traffic analytics dashboard](screenshots/13_analytics_dashboard.png)

### Recorded Traffic and Vehicle Views

#### Live Traffic Monitoring (recorded-file workflow)
![Recorded traffic monitoring view](screenshots/02_live_traffic_monitoring.png)

#### Vehicle Detection
![Vehicle detection view](screenshots/03_vehicle_detection.png)

#### Vehicle Tracking
![Vehicle tracking view](screenshots/04_vehicle_tracking.png)

#### Vehicle Counting
![Vehicle counting view](screenshots/05_vehicle_counting.png)

#### Traffic Density Analysis
![Traffic density view](screenshots/06_traffic_density_analysis.png)

#### Traffic Heatmap Import
![Traffic heatmap view](screenshots/07_traffic_heatmap.png)

### Review and Prediction Views

#### Accident Review
![Accident review view](screenshots/08_accident_detection.png)

#### ANPR
![ANPR view](screenshots/09_anpr_module.png)

#### Traffic Violations
![Traffic violation review view](screenshots/10_traffic_violations.png)

#### Emergency Vehicle Detection
![Emergency vehicle view](screenshots/11_emergency_vehicle_detection.png)

#### Traffic Prediction
![Traffic prediction view](screenshots/12_traffic_prediction.png)

### Map, Simulation, and Reporting

#### City Map
![City map view](screenshots/14_city_map.png)

#### Signal Simulator
![Signal timing simulator](screenshots/15_signal_simulator.png)

#### Digital Twin
![Traffic digital twin](screenshots/16_digital_twin.png)

#### Reports
![Reports and exports](screenshots/17_reports.png)

### Project and Account Views

#### Settings
![System settings](screenshots/18_settings.png)

#### About
![About project](screenshots/19_about.png)

Screenshots document the UI at capture time. They are not evidence of live traffic, configured weights, or measured model performance.

## 6. Technology Stack

| Layer | Technologies |
|---|---|
| Runtime | Python 3.11+ |
| User interface | Streamlit |
| Database and ORM | SQLite, SQLAlchemy 2 |
| Data handling | Pandas, NumPy |
| Charts | Plotly |
| Analytics | scikit-learn |
| Configuration | python-dotenv, YAML |
| Reports | ReportLab, CSV and JSON serialization |
| Optional computer vision | OpenCV, Ultralytics YOLO, PyTorch |
| Optional OCR / geospatial / other analysis | EasyOCR, Folium, XGBoost, SHAP (optional dependencies; not all are integrated into current UI workflows) |
| Tests and browser automation | pytest, Playwright (optional) |

See [requirements.txt](requirements.txt) and [requirements-optional.txt](requirements-optional.txt) for package constraints.

## 7. AI/ML Technologies

- **YOLO / Ultralytics:** Optional local detector loading and sampled-frame video inference. Supported labels depend on the weights supplied by the operator.
- **OpenCV:** Optional video metadata probing, decoding, and annotated MP4 writing.
- **Isolation Forest:** Scores numeric history when scikit-learn is installed and sufficient input values are supplied; a simple numeric fallback is used if unavailable.
- **Linear trend baseline:** Forecast helper fits a trend to recent supplied numeric values. It is not a trained XGBoost or LSTM model.
- **Centroid tracker:** Lightweight Python helper for matching supplied bounding boxes. It is not wired into the video UI inference pipeline and is not ByteTrack.
- **Density helper:** Estimates occupancy by summing detection box areas relative to a supplied frame area. It does not segment road regions.
- **Plate masking:** Demonstration text-masking utility only. No plate detector or OCR inference pipeline is included.

The current UI does not provide trained accident, helmet, seatbelt, emergency vehicle, or ANPR models. No accuracy or performance numbers are claimed.

## 8. System Architecture

```mermaid
flowchart LR
    Browser[Browser] <--> Streamlit[Streamlit app.py]
    Streamlit --> Auth[Authentication and role checks]
    Auth --> Database[SQLAlchemy]
    Database --> SQLite[(SQLite)]
    Streamlit --> Video[Recorded video workflow]
    Video --> OpenCV[OpenCV optional]
    Video --> YOLO[Local Ultralytics weights optional]
    Streamlit --> Analytics[Forecast and anomaly helpers]
    Streamlit --> Simulation[Simulation views]
    Streamlit --> Reports[CSV JSON PDF exports]
    Analytics --> Database
    Video --> Database
    Reports --> LocalFiles[Local report output]
```

`src/settings.py` loads project-root environment settings and resolves relative file paths from the project root. For component and data-flow details, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## 9. Project Workflow

1. Start the Streamlit app; SQLAlchemy creates missing tables and configured admin provisioning runs.
2. Sign in with credentials from the local `.env` file.
3. Select a view and provide recorded footage, CSV data, coordinates, or numeric values as applicable.
4. The application validates supported uploads and runs only the local functions whose dependencies and data are available.
5. Review the displayed results; safety-related output is not treated as a confirmed finding.
6. Save available records and download local CSV, JSON, PDF, or annotated-video output.

## 10. Complete Project Structure

```text
.
├── app.py
├── assets/
│   └── styles.css
├── config.yaml
├── data/
│   └── samples/
│       ├── traffic_demo.avi
│       ├── traffic_demo.mov
│       └── traffic_demo.mp4
├── docs/
│   ├── API_DOCUMENTATION.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE_SCHEMA.md
│   ├── FUTURE_SCOPE.md
│   ├── INSTALLATION.md
│   ├── MODEL_DOCUMENTATION.md
│   ├── PROJECT_REPORT.md
│   ├── SCREENSHOTS.md
│   ├── TESTING_REPORT.md
│   └── USER_GUIDE.md
├── models/
│   └── README.md
├── screenshots/
│   ├── 01_dashboard.png
│   ├── 02_live_traffic_monitoring.png
│   ├── 03_vehicle_detection.png
│   ├── 04_vehicle_tracking.png
│   ├── 05_vehicle_counting.png
│   ├── 06_traffic_density_analysis.png
│   ├── 07_traffic_heatmap.png
│   ├── 08_accident_detection.png
│   ├── 09_anpr_module.png
│   ├── 10_traffic_violations.png
│   ├── 11_emergency_vehicle_detection.png
│   ├── 12_traffic_prediction.png
│   ├── 13_analytics_dashboard.png
│   ├── 14_city_map.png
│   ├── 15_signal_simulator.png
│   ├── 16_digital_twin.png
│   ├── 17_reports.png
│   ├── 18_settings.png
│   ├── 19_about.png
│   └── screenshot_report.md
├── scripts/
│   └── capture_screenshots.py
├── src/
│   ├── __init__.py
│   ├── accident_detector.py
│   ├── analytics.py
│   ├── anomaly_detector.py
│   ├── anpr.py
│   ├── authentication.py
│   ├── camera_manager.py
│   ├── chatbot.py
│   ├── database.py
│   ├── density_analyzer.py
│   ├── detector.py
│   ├── digital_twin.py
│   ├── emergency_detector.py
│   ├── explainable_ai.py
│   ├── gis_manager.py
│   ├── pollution_analyzer.py
│   ├── report_generator.py
│   ├── route_simulator.py
│   ├── settings.py
│   ├── signal_simulator.py
│   ├── speed_estimator.py
│   ├── tracker.py
│   ├── traffic_predictor.py
│   ├── validators.py
│   ├── vehicle_counter.py
│   ├── video_processor.py
│   ├── violation_detector.py
│   └── weather_analyzer.py
├── tests/
│   ├── test_anpr.py
│   ├── test_authentication.py
│   ├── test_counter.py
│   ├── test_database.py
│   ├── test_density.py
│   ├── test_detector.py
│   ├── test_prediction.py
│   ├── test_report_generator.py
│   ├── test_tracker.py
│   └── test_validators.py
├── .env.example
├── .gitignore
├── .streamlit/config.toml
├── DEVELOPMENT_PROGRESS.md
├── pyproject.toml
├── README.md
├── requirements-optional.txt
└── requirements.txt
```

Runtime uploads, generated reports, processed media, `.env`, the local database, caches, and model weights are deliberately excluded from Git.

## 11. System Requirements

- Windows, macOS, or Linux.
- Python 3.11 or newer.
- Internet access for installing Python packages.
- Optional: CPU/GPU resources appropriate for the selected local model.
- Optional: authorized recorded footage, compatible licensed model weights, and optional dependencies.

## 12. Installation Guide

From the project directory, create a Python environment, install core dependencies, and prepare local configuration:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set a unique administrator password of at least 12 characters. Keep `.env` private. Further setup details are in [docs/INSTALLATION.md](docs/INSTALLATION.md).

## 13. Virtual Environment Setup

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

To leave the environment, run `deactivate`.

## 14. Dependency Installation

Core packages:

```bash
python -m pip install -r requirements.txt
```

Optional computer vision, OCR, mapping, and research packages:

```bash
python -m pip install -r requirements-optional.txt
```

For browser screenshot automation, install Chromium separately:

```bash
python -m playwright install chromium
```

Optional packages are not all used by the current UI. Install only the extras needed for your workflow.

## 15. Dataset and Model Setup

No real traffic datasets or trained weights are included. The three `data/samples/traffic_demo.*` clips are synthetic animated videos for upload-format testing only; they are not camera recordings and must not be used to claim model accuracy.

To enable YOLO video processing:

1. Install compatible OpenCV and Ultralytics packages from the optional requirements.
2. Obtain model weights whose license permits your intended use.
3. Place weights at `models/yolo-weights.pt`, or set `TRAFFIC_MODEL_PATH`.
4. Upload an authorized recorded MP4, AVI, or MOV file in **Video Upload and Analysis**.

The UI reports model inference unavailable until a weights file is configured. Specialized ANPR, accident, helmet, seatbelt, and emergency vehicle model pipelines are not supplied. See [models/README.md](models/README.md) and [docs/MODEL_DOCUMENTATION.md](docs/MODEL_DOCUMENTATION.md).

## 16. Environment Variables

Copy `.env.example` to `.env` and replace the administrator placeholders locally. Do not commit the `.env` file or put real credentials in documentation.

```dotenv
TRAFFIC_DATABASE_URL=sqlite:///data/traffic.db
TRAFFIC_MODEL_PATH=models/yolo-weights.pt
TRAFFIC_UPLOAD_DIR=data/uploads
TRAFFIC_OUTPUT_DIR=data/processed
TRAFFIC_REPORT_DIR=data/reports
TRAFFIC_ADMIN_USERNAME=your-admin-name
TRAFFIC_ADMIN_PASSWORD=replace_with_a_unique_password_of_at_least_12_characters
```

| Variable | Purpose |
|---|---|
| `TRAFFIC_DATABASE_URL` | SQLAlchemy URL; SQLite is the default. |
| `TRAFFIC_MODEL_PATH` | Optional local YOLO weights location. |
| `TRAFFIC_UPLOAD_DIR` | Runtime video upload location. |
| `TRAFFIC_OUTPUT_DIR` | Annotated video output location. |
| `TRAFFIC_REPORT_DIR` | Report output location. |
| `TRAFFIC_ADMIN_USERNAME` | Configured first administrator name. |
| `TRAFFIC_ADMIN_PASSWORD` | First administrator password; at least 12 characters. |

Relative file paths resolve from the project root. A configured administrator password is applied during startup provisioning.

### Streamlit Community Cloud secrets

Do not upload a `.env` file to Community Cloud. In the deployed app, open **Settings > Secrets** and add the following TOML, replacing the password placeholder with a private password of at least 12 characters:

```toml
TRAFFIC_ADMIN_USERNAME = "your-admin-name"
TRAFFIC_ADMIN_PASSWORD = "replace-with-a-private-password-of-12-or-more-characters"
```

Save the secrets and reboot the app. Environment variables still take precedence when both configuration sources are available.

## 17. How to Run the Application

From the project root, with the virtual environment activated:

```powershell
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) and sign in using the local administrator settings. The app creates missing database tables at startup. Stop it with `Ctrl+C`.

## 18. Application Modules Explained

### Main application views

`app.py` provides authentication, a sidebar with 32 views, metrics, and the UI workflows. Views include:

- Executive Dashboard, City Traffic Command Center, Analysis History, and Model Performance.
- Live Traffic Monitoring, Video Upload and Analysis, Vehicle Detection, Vehicle Tracking, Vehicle Counting, Traffic Density, Traffic Heatmaps, and Speed Estimation.
- Accident Detection, ANPR Recognition, Traffic Violation Analytics, Emergency Vehicle Detection, Traffic Prediction, and Traffic Anomaly Detection.
- Traffic Digital Twin, Signal Timing Simulator, Emergency Route Simulator, and GIS Traffic Map.
- Pollution Analytics, Weather Impact Analysis, Public Transport Analytics, AI Traffic Chatbot, and Explainable AI.
- Multi-Camera Management, Reports and Exports, User Management, System Settings, and About Project.

### Python module groups

| Module(s) | Responsibility |
|---|---|
| `authentication.py`, `database.py`, `settings.py` | Account authentication, SQLAlchemy persistence, environment configuration, and project paths. |
| `validators.py`, `video_processor.py`, `detector.py` | Upload validation, metadata probing, sampled video inference, and optional YOLO loading. |
| `tracker.py`, `vehicle_counter.py`, `density_analyzer.py`, `speed_estimator.py` | Tracking/count helper, occupancy calculation, and calibrated speed helper. |
| `traffic_predictor.py`, `anomaly_detector.py`, `analytics.py`, `explainable_ai.py` | Simple forecasting, anomaly scoring, saved-count aggregation, and descriptive feature ranking. |
| `accident_detector.py`, `anpr.py`, `violation_detector.py`, `emergency_detector.py` | Review/helper functions; specialized trained inference pipelines are not bundled. |
| `camera_manager.py`, `gis_manager.py`, `pollution_analyzer.py`, `weather_analyzer.py` | Camera metadata, coordinate validation, and imported data helpers. |
| `digital_twin.py`, `signal_simulator.py`, `route_simulator.py`, `chatbot.py` | Small simulation and local-response helpers. |
| `report_generator.py` | Local CSV, JSON, and PDF outputs. |
| `scripts/capture_screenshots.py` | Playwright-based UI screenshot capture and report generation. |

See [docs/USER_GUIDE.md](docs/USER_GUIDE.md) for per-view usage.

## 19. Database Information

The default database is SQLite at `data/traffic.db`. SQLAlchemy defines three physical tables:

- `users`: unique username, password hash, role, active state, and creation timestamp.
- `records`: record kind, optional owner, label, JSON payload, and creation timestamp.
- `activity_logs`: username, action, optional details, and timestamp.

Camera, analysis, count, and incident records are logical `kind` values stored in the shared `records` table; they are not separate physical tables. See [docs/DATABASE_SCHEMA.md](docs/DATABASE_SCHEMA.md).

## 20. Testing Instructions

Run the unit tests from the project root:

```powershell
python -m pytest
```

Compile the Python sources:

```powershell
python -m compileall -q app.py src tests scripts
```

For UI capture, start the app first, install Playwright and Chromium, and then run `python scripts/capture_screenshots.py`. The script uses the configured local login, checks the Streamlit health endpoint, continues after individual view failures, writes a report, and does not stop the app.

## 21. Troubleshooting

| Problem | Suggested check |
|---|---|
| `python` or `py` is unavailable | Install Python 3.11+ and ensure the interpreter is available in PATH. |
| Admin configuration error | Set `TRAFFIC_ADMIN_USERNAME` and a password of at least 12 characters in `.env`, then restart. |
| Port 8501 is occupied | Stop the other local server or run Streamlit with `--server.port 8502`. |
| Video metadata is unavailable | Install optional OpenCV and verify the video can be opened locally. |
| YOLO is unavailable | Install optional Ultralytics and configure a compatible, licensed weights file. |
| Playwright cannot open Chromium | Run `python -m playwright install chromium`. |
| Screenshot script reports server unavailable | Start Streamlit and check `http://localhost:8501/_stcore/health`. |
| PDF export reports a missing package | Install core dependencies again; ReportLab is listed in `requirements.txt`. |

## 22. Privacy and Responsible AI

- Use only footage and datasets you are authorized to process.
- Keep `.env`, passwords, tokens, local database files, and sensitive uploads out of version control.
- Protect or redact license plates and other personal data before sharing screenshots or outputs.
- Treat incident and violation content as unverified review material; no automatic penalty is issued.
- Use only coordinates supplied by the operator; the system does not invent GPS locations.
- No live camera feed, traffic controller, enforcement system, or emergency dispatch service is connected.
- Review model and dataset licenses before using optional weights or data.

## 23. Limitations

- This is a research prototype, not a validated or safety-certified production system.
- No trained weights, datasets, or measured accuracy results are included.
- Video inference depends on optional packages and compatible local YOLO weights.
- Vehicle tracking helper is not integrated into video processing; the app does not promise tracked IDs.
- UI density is based on a supplied occupancy ratio; there is no road-region segmentation.
- Speed helper requires camera calibration; speed is not inferred automatically by the UI.
- ANPR, specialized violation detection, accident confirmation, and emergency recognition are not implemented as trained end-to-end pipelines.
- Forecasting and signal/route scenarios use simple numerical baselines, not trained predictors or road-network solvers.
- SUMO integration, persistent retention enforcement, database migrations, and external authentication are not implemented.

## 24. Future Enhancements

- Integrate calibrated vehicle tracking and counting into the full video workflow.
- Evaluate licensed models on consented, labeled local datasets and publish reproducible metrics.
- Expand typed database records, migrations, backup/restore, and retention controls.
- Add documented SUMO integration and configurable road-network simulation.
- Improve accessibility, responsive layouts, and automated UI regression tests.
- Add richer report filtering and export of selected analysis records.

## 25. Contributing Guidelines

Contributions should preserve the research and safety boundaries described above.

1. Open an issue describing the proposed change or bug.
2. Create a focused branch and keep changes scoped.
3. Do not commit `.env`, credentials, personal traffic footage, private databases, or unlicensed model files.
4. Add or update focused tests and relevant documentation.
5. Run `python -m pytest` and `python -m compileall -q app.py src tests scripts`.
6. Describe optional dependencies, data requirements, and limitations in the pull request.

## 26. Author Information

- **Author:** lokesh kumar
- **Institution:** guru nanak dev engineering college
- **Project type:** Academic/research prototype

## 27. License

No license is currently declared in this repository. Unless an explicit license is added by the rights holder, all rights are reserved by default. Confirm the ownership and licensing of code, screenshots, datasets, and model weights before redistribution.
