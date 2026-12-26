# Architecture

## Runtime shape

`app.py` is the only Streamlit entry point. It initializes SQLAlchemy tables, provisions the configured first administrator, checks the authenticated Streamlit session, renders sidebar navigation, and dispatches the selected view.

```text
Browser ── HTTP/WebSocket ── Streamlit app.py
                              ├─ src/authentication.py
                              ├─ src/database.py ── SQLAlchemy ── SQLite
                              ├─ src/video_processor.py ── OpenCV / optional YOLO
                              ├─ src analytics/simulation/validation modules
                              └─ local data uploads, processed output, reports
```

## Configuration and paths

`src/settings.py` loads the project-root `.env`. Relative upload, output, report, and model paths are resolved relative to the project root. SQLite is the default backend.

## Data flow

1. The user authenticates using a scrypt password hash.
2. The selected sidebar view accepts supplied media, entered values, or CSV data.
3. Input validation and a feature module produce a local result when dependencies/data permit.
4. Persisted records are written to `records` as JSON payloads tagged with a `kind`.
5. Users can inspect records and create local CSV/JSON/PDF exports.

## Computer vision

OpenCV probes and samples video frames. If compatible Ultralytics YOLO weights are present locally, the video processor predicts on sampled frames and writes an annotated MP4. There is no automatic model download. Specialized accident, ANPR, helmet, seatbelt, and emergency models are not bundled.

## Trust and safety boundaries

- Accident and violation findings are review candidates, never confirmed outcomes.
- Signal and route tools are numerical simulations with no controller/dispatch integration.
- No GPS data is fabricated.
- Absence of models, data, or camera calibration is represented as unavailable.
- SQLite persistence is local by default; deployment security and backups remain the operator's responsibility.
