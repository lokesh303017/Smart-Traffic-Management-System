# Installation

## Requirements

- Python 3.11+
- Windows, macOS, or Linux
- Internet access for Python packages
- Optional OpenCV/Ultralytics, licensed model weights, and an available CPU/GPU for video inference
- Optional Playwright Chromium for automated screenshots

## Create an environment

Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Set `TRAFFIC_ADMIN_USERNAME` and a unique `TRAFFIC_ADMIN_PASSWORD` of at least 12 characters. Keep `.env` private.

## Optional packages

```powershell
python -m pip install -r requirements-optional.txt
```

This installs optional vision, OCR, mapping, analytics, and browser automation packages. Playwright's browser must also be installed:

```powershell
python -m playwright install chromium
```

## Start

```powershell
python -m streamlit run app.py
```

Open `http://localhost:8501`. The entry point initializes database tables and provisions the configured admin account. The application does not download model weights or datasets.

## Test and capture UI

```powershell
python -m pytest
python scripts/capture_screenshots.py
```

The capture script expects the Streamlit server to already be running. Detailed behavior is documented in [SCREENSHOTS.md](SCREENSHOTS.md).
