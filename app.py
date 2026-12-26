from __future__ import annotations

import os
from pathlib import Path
from datetime import datetime, timedelta

import pandas as pd
import plotly.express as px
import streamlit as st

from src.authentication import authenticate, provision_admin
from src.database import init_db, add_record, list_records, log_activity
from src.detector import ModelManager
from src.settings import MODEL_PATH

init_db()
try:
    provision_admin()
except ValueError as exc:
    st.set_page_config(page_title="Configuration required", layout="centered", page_icon="⚠")
    st.error(str(exc))
    st.info(
        "Local: set TRAFFIC_ADMIN_USERNAME and TRAFFIC_ADMIN_PASSWORD in .env. "
        "Streamlit Community Cloud: add both keys under app Settings > Secrets, then reboot."
    )
    st.stop()

st.set_page_config(page_title="AI Smart City Traffic Intelligence", layout="wide", page_icon="🚦")
css = Path("assets/styles.css")
if css.exists():
    st.markdown(f"<style>{css.read_text()}</style>", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None
if "session_started" not in st.session_state:
    st.session_state.session_started = datetime.now()

session_timeout = timedelta(minutes=60)
if st.session_state.user and datetime.now() - st.session_state.session_started > session_timeout:
    st.session_state.user = None
    st.session_state.session_started = datetime.now()
    st.rerun()

def login():
    left, center, right = st.columns([1, 1.25, 1])
    with center:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(
            '<div class="content-panel" style="padding:28px">'
            '<div style="font-size:44px">🚦</div>'
            '<h2 style="margin-bottom:4px">Traffic Intelligence</h2>'
            '<p style="color:#91a9bc">Secure command center for recorded footage and imported analytics</p>'
            '</div>',
            unsafe_allow_html=True,
        )
        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Sign in to command center", use_container_width=True)
            if submitted:
                user = authenticate(username, password)
                if user:
                    st.session_state.user = user
                    st.session_state.session_started = datetime.now()
                    st.rerun()
                else:
                    st.error("Invalid credentials or inactive account.")
        st.caption("Academic research environment • Human verification required • No real signal control")

if st.session_state.user is None:
    login()
    st.stop()

user = st.session_state.user
pages = [
    "Executive Dashboard", "City Traffic Command Center", "Live Traffic Monitoring",
    "Video Upload and Analysis", "Vehicle Detection", "Vehicle Tracking",
    "Vehicle Counting", "Traffic Density", "Traffic Heatmaps", "Speed Estimation",
    "Accident Detection", "ANPR Recognition", "Traffic Violation Analytics",
    "Emergency Vehicle Detection", "Traffic Prediction", "Traffic Anomaly Detection",
    "Traffic Digital Twin", "Signal Timing Simulator", "Emergency Route Simulator",
    "GIS Traffic Map", "Pollution Analytics", "Weather Impact Analysis",
    "Public Transport Analytics", "AI Traffic Chatbot", "Explainable AI",
    "Multi-Camera Management", "Reports and Exports", "Analysis History",
    "Model Performance", "User Management", "System Settings", "About Project",
]

with st.sidebar:
    st.markdown(
        '<div style="padding:8px 4px 14px">'
        '<div style="font-size:28px">🚦</div>'
        '<div style="font-size:17px;font-weight:700">Traffic Intelligence</div>'
        '<div style="color:#7894a8;font-size:12px">CITY OPERATIONS • RESEARCH</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.caption(f"Signed in · {user['username']} · {user['role'].upper()}")
    page = st.radio("Navigation", pages, label_visibility="collapsed")
    if st.button("Sign out"):
        log_activity(user["username"], "logout")
        st.session_state.user = None
        st.session_state.session_started = datetime.now()
        st.rerun()

def kpis():
    records = list_records(limit=500)
    analyses = sum(r["kind"] == "analysis" for r in records)
    cameras = sum(r["kind"] == "camera" for r in records)
    incidents = sum(r["kind"] == "incident_review" for r in records)
    model_ready = MODEL_PATH.is_file()
    cols = st.columns(4)
    for col, title, value, accent in zip(
        cols,
        ["Analysis records", "Cameras", "Review events", "Vision model"],
        [analyses, cameras, incidents, "Configured" if model_ready else "Not configured"],
        ["#52dbe2", "#79a8ff", "#f7b84b", "#72dda2"],
    ):
        with col:
            st.markdown(
                f'<div class="kpi"><h3>{title}</h3><h2 style="color:{accent}">{value}</h2></div>',
                unsafe_allow_html=True,
            )

def common_chart(title: str):
    st.subheader(title)
    df = pd.DataFrame({"Category": ["Cars", "Buses", "Trucks", "Motorcycles", "Bicycles"],
                       "Supplied count": [0, 0, 0, 0, 0]})
    st.plotly_chart(px.bar(df, x="Category", y="Supplied count"), use_container_width=True)

kpi_title = {
    "Executive Dashboard": "System overview and operational indicators",
    "City Traffic Command Center": "Live command workspace for research and review",
    "Video Upload and Analysis": "Upload recorded footage and run validated processing",
}
st.markdown(
    f'<div class="page-header"><div><h1>{page}</h1>'
    f'<p>{kpi_title.get(page, "Recorded data, simulation and human-review tools")}</p></div>'
    f'<div class="status-chip">● SYSTEM AVAILABLE</div></div>',
    unsafe_allow_html=True,
)
kpis()

if page in {"Executive Dashboard", "City Traffic Command Center"}:
    left, right = st.columns(2)
    with left:
        st.subheader("Recent analysis records")
        rows = list_records(limit=20)
        if rows:
            st.dataframe(
                pd.DataFrame([{
                    "Kind": r["kind"],
                    "Label": r["label"] or "Untitled",
                    "Created": r["created_at"].strftime("%Y-%m-%d %H:%M"),
                } for r in rows]),
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.info("No records yet. Complete an analysis or save imported counts.")
    with right:
        st.subheader("Vehicle category distribution")
        from src.analytics import category_distribution
        frame = category_distribution(list_records(limit=500))
        if frame.empty:
            st.info("Category totals will appear after an analysis is saved.")
        else:
            chart = px.bar(frame, x="category", y="count", color="category",
                           labels={"category": "Vehicle category", "count": "Count"})
            chart.update_layout(showlegend=False, height=320, paper_bgcolor="rgba(0,0,0,0)",
                                plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(chart, use_container_width=True)

elif page in {"Video Upload and Analysis", "Vehicle Detection", "Live Traffic Monitoring"}:
    from src.validators import validate_upload
    from src.video_processor import probe_video
    from src.settings import UPLOAD_DIR, OUTPUT_DIR
    uploaded = st.file_uploader("Upload a recorded MP4, AVI or MOV file", type=["mp4", "avi", "mov"])
    if uploaded:
        try:
            validate_upload(uploaded.name, uploaded.size)
            path = UPLOAD_DIR / uploaded.name
            path.write_bytes(uploaded.getbuffer())
            status = probe_video(path)
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Duration", f"{status.get('duration_seconds', 0):.1f} s")
            col2.metric("Frame count", status.get("frames", 0))
            col3.metric("Resolution",
                        f"{status.get('width', 0)} × {status.get('height', 0)}")
            col4.metric("Frame rate", f"{status.get('fps', 0):.1f} fps")
            confidence = st.slider("Detection confidence", 0.10, 0.95, 0.35, 0.05)
            frame_stride = st.slider("Frame sampling stride", 1, 10, 3)
            if st.button("Process recorded video", use_container_width=True):
                model_status = ModelManager.status(MODEL_PATH)
                if not model_status["available"]:
                    st.warning(model_status["message"])
                else:
                    progress = st.progress(0.0)
                    progress_text = st.empty()

                    def update_progress(value: float, message: str) -> None:
                        progress.progress(value)
                        progress_text.caption(message)

                    try:
                        from src.video_processor import process_recorded_video
                        output = OUTPUT_DIR / f"{path.stem}_annotated.mp4"
                        result = process_recorded_video(
                            path,
                            MODEL_PATH,
                            output,
                            confidence=confidence,
                            frame_stride=frame_stride,
                            progress_callback=update_progress,
                        )
                        add_record("analysis", result, f"Recorded video: {path.name}", user["id"])
                        st.success("Video processing completed. A reviewable record was saved.")
                        st.dataframe(pd.DataFrame([{
                            "category": category,
                            "detections": count,
                        } for category, count in result["counts"].items()]), use_container_width=True)
                        if output.exists():
                            st.download_button(
                                "Download annotated video",
                                output.read_bytes(),
                                file_name=output.name,
                                mime="video/mp4",
                                use_container_width=True,
                            )
                    except Exception as exc:
                        st.error(f"Processing failed: {exc}")
        except ValueError as exc:
            st.error(str(exc))

elif page == "Vehicle Tracking":
    st.info("The centroid fallback is available for supplied detections. ByteTrack-compatible Ultralytics tracking requires configured weights.")

elif page == "Vehicle Counting":
    counts_text = st.text_area("Enter comma-separated counts (car=10,bus=2,truck=3)")
    if st.button("Save counts"):
        counts = {}
        for item in counts_text.split(","):
            if "=" in item:
                key, value = item.split("=", 1)
                try: counts[key.strip()] = int(value)
                except ValueError: st.error(f"Invalid count: {value}")
        add_record("vehicle_counts", {"counts": counts}, "Manual imported counts")
        st.success("Vehicle counts saved.")

elif page == "Traffic Density":
    occupied = st.slider("Occupied road-region proportion", 0.0, 1.0, 0.0)
    level = "Low" if occupied <= 0.15 else "Moderate" if occupied <= 0.35 else "High"
    st.metric("Density level", level)
    st.caption("Calculated from the supplied occupancy proportion; no physical region is inferred.")

elif page == "Traffic Heatmaps":
    uploaded = st.file_uploader("Import measured x, y and intensity CSV", type=["csv"], key="heatmap_csv")
    if uploaded:
        data = pd.read_csv(uploaded)
        required = {"x", "y", "intensity"}
        if not required.issubset(data.columns):
            st.error("CSV must contain x, y and intensity columns.")
        else:
            chart = px.density_heatmap(data, x="x", y="y", z="intensity",
                                       labels={"intensity": "Measured intensity"})
            chart.update_layout(height=480, paper_bgcolor="rgba(0,0,0,0)",
                                plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(chart, use_container_width=True)
    else:
        st.info("Upload measured spatial data. No synthetic heatmap is generated.")

elif page == "Speed Estimation":
    ppm = st.number_input("Pixels per meter", min_value=0.0, value=0.0)
    distance = st.number_input("Observed displacement in pixels", min_value=0.0, value=0.0)
    duration = st.number_input("Elapsed seconds", min_value=0.0, value=0.0)
    if st.button("Calculate"):
        speed = None if ppm <= 0 or duration <= 0 else round(distance / ppm / duration * 3.6, 2)
        st.metric("Estimated speed", "Unavailable" if speed is None else f"{speed} km/h")

elif page == "Accident Detection":
    st.markdown('<div class="warning">Outputs are incident-review candidates only and require human verification.</div>', unsafe_allow_html=True)
    if st.button("Create reviewed incident record"):
        add_record("incident_review", {"status": "pending_human_review", "claim": "No accident confirmed"})
        st.success("Review candidate saved.")

elif page == "ANPR Recognition":
    st.warning("ANPR is unavailable until a licensed plate detector and EasyOCR are configured.")
    text = st.text_input("Demonstration text (not a real plate)")
    if text:
        from src.anpr import mask_plate
        st.code(mask_plate(text))

elif page == "Traffic Violation Analytics":
    st.warning("Violation findings require evidence review. No penalty or enforcement result is generated.")

elif page == "Emergency Vehicle Detection":
    st.info("Experimental emergency vehicle classes require specialized licensed models.")

elif page == "Traffic Prediction":
    values = st.text_input("Historical hourly volumes, comma separated")
    if st.button("Generate baseline forecast"):
        try:
            parsed = [float(v.strip()) for v in values.split(",") if v.strip()]
            from src.traffic_predictor import forecast_last_value
            forecast = forecast_last_value(parsed)
            st.plotly_chart(px.line(y=forecast, labels={"x": "Future interval", "y": "Volume"}), use_container_width=True)
        except ValueError:
            st.error("Enter valid numeric values.")

elif page == "Traffic Anomaly Detection":
    values = st.text_input("Historical volume values")
    if st.button("Score anomalies"):
        try:
            parsed = [float(v.strip()) for v in values.split(",") if v.strip()]
            from src.anomaly_detector import isolation_forest_scores
            st.dataframe(pd.DataFrame({"value": parsed, "anomaly_score": isolation_forest_scores(parsed)}),
                         use_container_width=True)
        except ValueError:
            st.error("Enter valid numeric values.")

elif page == "Traffic Digital Twin":
    count = st.slider("Simulated vehicles", 0, 200, 20)
    from src.digital_twin import build_twin_layout
    st.json(build_twin_layout(count))
    st.plotly_chart(px.scatter(pd.DataFrame({"x": [i % 10 for i in range(count)],
                                             "y": [(i // 10) % 10 for i in range(count)]}), x="x", y="y"),
                    use_container_width=True)

elif page == "Signal Timing Simulator":
    fixed = st.number_input("Fixed phase seconds", 1, 300, 60)
    adaptive = st.number_input("Adaptive phase seconds", 1, 300, 45)
    from src.signal_simulator import compare_timings
    st.json(compare_timings(fixed, adaptive))

elif page == "Emergency Route Simulator":
    distance = st.number_input("Distance km", 0.1, 1000.0, 10.0)
    congestion = st.number_input("Congestion factor", 1.0, 5.0, 1.2)
    from src.route_simulator import compare_routes
    st.json(compare_routes(distance, congestion))

elif page == "GIS Traffic Map":
    lat = st.number_input("Latitude", -90.0, 90.0, 0.0)
    lon = st.number_input("Longitude", -180.0, 180.0, 0.0)
    if lat != 0 or lon != 0:
        st.map(pd.DataFrame({"lat": [lat], "lon": [lon]}))
    else:
        st.info("No GPS coordinates have been supplied.")

elif page in {"Pollution Analytics", "Weather Impact Analysis"}:
    uploaded = st.file_uploader("Upload measured CSV data", type=["csv"], key=page)
    if uploaded:
        frame = pd.read_csv(uploaded)
        st.dataframe(frame, use_container_width=True)
        st.caption("Only uploaded measured data is displayed.")

elif page == "Public Transport Analytics":
    uploaded = st.file_uploader("Upload public transport CSV", type=["csv"], key="transport_csv")
    if uploaded:
        frame = pd.read_csv(uploaded)
        st.dataframe(frame, use_container_width=True, hide_index=True)
        numeric = frame.select_dtypes(include="number")
        if not numeric.empty:
            first_column = numeric.columns[0]
            st.plotly_chart(px.line(frame, y=first_column,
                                    labels={"index": "Record", first_column: "Measured volume"}),
                            use_container_width=True)
    else:
        st.info("Upload measured public transport data to view trends.")

elif page == "AI Traffic Chatbot":
    question = st.text_input("Ask a question about supplied analytics")
    if st.button("Answer"):
        from src.chatbot import local_answer
        st.write(local_answer(question, {"density": "not supplied", "counts": "not supplied"}))

elif page == "Explainable AI":
    values = st.text_input("Numeric feature values")
    if st.button("Describe feature importance"):
        try:
            from src.explainable_ai import linear_feature_importance
            parsed = [float(v.strip()) for v in values.split(",") if v.strip()]
            st.json(linear_feature_importance(parsed))
        except ValueError:
            st.error("Enter valid numeric values.")

elif page == "Multi-Camera Management":
    with st.form("camera"):
        label = st.text_input("Camera label")
        source = st.text_input("Source (recorded file path or configured URL)")
        lat = st.text_input("Latitude (optional)")
        lon = st.text_input("Longitude (optional)")
        submitted = st.form_submit_button("Add camera")
        if submitted:
            try:
                from src.camera_manager import add_camera
                add_camera(label, source,
                           float(lat) if lat else None, float(lon) if lon else None)
                st.success("Camera record saved.")
            except (ValueError, TypeError) as exc:
                st.error(str(exc))
    from src.camera_manager import cameras
    st.dataframe(pd.DataFrame(cameras()), use_container_width=True)

elif page == "Reports and Exports":
    payload = {"project": "AI Smart City Traffic Intelligence",
               "record_count": len(list_records(limit=500)),
               "limitations": "Recorded research data; no real-world controls"}
    col1, col2, col3 = st.columns(3)
    from src.report_generator import export_csv, export_json, export_pdf
    if col1.button("Export CSV"):
        path = export_csv(payload, "traffic_report")
        st.download_button("Download CSV", path.read_bytes(), path.name)
    if col2.button("Export JSON"):
        path = export_json(payload, "traffic_report")
        st.download_button("Download JSON", path.read_bytes(), path.name)
    if col3.button("Export PDF"):
        try:
            path = export_pdf("AI Smart City Traffic Intelligence", payload, "traffic_report")
            st.download_button("Download PDF", path.read_bytes(), path.name)
        except RuntimeError as exc:
            st.error(str(exc))

elif page == "Analysis History":
    kind = st.selectbox("Record kind", ["All", "analysis", "camera", "incident_review", "vehicle_counts"])
    rows = list_records(None if kind == "All" else kind)
    st.dataframe(pd.DataFrame([{"id": r["id"], "kind": r["kind"], "label": r["label"], "payload": r["payload"]} for r in rows]),
                 use_container_width=True)

elif page == "Model Performance":
    status = ModelManager.status(MODEL_PATH)
    st.json(status)
    st.caption("No accuracy claim is displayed until measured model evaluation data is supplied.")

elif page == "User Management":
    if user["role"] != "admin":
        st.warning("Administrator role required.")
    else:
        from src.authentication import create_user
        with st.form("create_user"):
            username = st.text_input("Username")
            password = st.text_input("Temporary password", type="password")
            role = st.selectbox("Role", ["analyst", "admin"])
            if st.form_submit_button("Create account"):
                try:
                    create_user(username, password, role)
                    st.success("Account created.")
                except ValueError as exc:
                    st.error(str(exc))

elif page == "System Settings":
    st.code(f"Model path: {MODEL_PATH}")
    st.code(f"Upload directory: {os.getenv('TRAFFIC_UPLOAD_DIR', 'data/uploads')}")
    st.caption("Secrets must be configured with environment variables, never in this page.")

else:
    st.header("About the Project")
    st.write("An academic/research platform for recorded traffic footage, imported data, and traffic simulations.")
