from __future__ import annotations

import argparse
import os
from datetime import datetime
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

from dotenv import dotenv_values
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
SCREENSHOT_DIR = ROOT / "screenshots"
VIEWPORT = {"width": 1920, "height": 1080}
CAPTURES = [
    ("01_dashboard.png", "Executive Dashboard"),
    ("02_live_traffic_monitoring.png", "Live Traffic Monitoring"),
    ("03_vehicle_detection.png", "Vehicle Detection"),
    ("04_vehicle_tracking.png", "Vehicle Tracking"),
    ("05_vehicle_counting.png", "Vehicle Counting"),
    ("06_traffic_density_analysis.png", "Traffic Density"),
    ("07_traffic_heatmap.png", "Traffic Heatmaps"),
    ("08_accident_detection.png", "Accident Detection"),
    ("09_anpr_module.png", "ANPR Recognition"),
    ("10_traffic_violations.png", "Traffic Violation Analytics"),
    ("11_emergency_vehicle_detection.png", "Emergency Vehicle Detection"),
    ("12_traffic_prediction.png", "Traffic Prediction"),
    ("13_analytics_dashboard.png", "City Traffic Command Center"),
    ("14_city_map.png", "GIS Traffic Map"),
    ("15_signal_simulator.png", "Signal Timing Simulator"),
    ("16_digital_twin.png", "Traffic Digital Twin"),
    ("17_reports.png", "Reports and Exports"),
    ("18_settings.png", "System Settings"),
    ("19_about.png", "About Project"),
]


def server_is_available(url: str) -> tuple[bool, str]:
    try:
        with urlopen(f"{url.rstrip('/')}/_stcore/health", timeout=5) as response:
            body = response.read().decode("utf-8", errors="replace").strip()
            return response.status == 200 and body == "ok", body
    except (URLError, TimeoutError, OSError) as exc:
        return False, str(exc)


def write_report(results: list[dict], server_message: str) -> None:
    report_path = SCREENSHOT_DIR / "screenshot_report.md"
    captured = sum(item["status"] == "Captured" for item in results)
    lines = [
        "# Screenshot Capture Report",
        "",
        f"- Capture date: {datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Application health: {server_message}",
        f"- Captured: {captured}/{len(results)}",
        "",
        "| Page | Screenshot | Status | Details |",
        "|---|---|---|---|",
    ]
    for item in results:
        lines.append(
            f"| {item['page']} | `{item['filename']}` | {item['status']} | "
            f"{item['details'].replace('|', '/').replace(chr(10), ' ')} |"
        )
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture screenshots of the running Streamlit app.")
    parser.add_argument("--url", default=os.getenv("TRAFFIC_APP_URL", "http://127.0.0.1:8501"))
    args = parser.parse_args()
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

    available, message = server_is_available(args.url)
    if not available:
        results = [
            {"page": page, "filename": filename, "status": "Failed",
             "details": f"Application health check failed: {message}"}
            for filename, page in CAPTURES
        ]
        write_report(results, f"Unavailable: {message}")
        print(f"Application is unavailable at {args.url}: {message}")
        return 1

    config = dotenv_values(ROOT / ".env")
    username = os.getenv("TRAFFIC_ADMIN_USERNAME", config.get("TRAFFIC_ADMIN_USERNAME", ""))
    password = os.getenv("TRAFFIC_ADMIN_PASSWORD", config.get("TRAFFIC_ADMIN_PASSWORD", ""))
    if not username or not password:
        raise RuntimeError("Set TRAFFIC_ADMIN_USERNAME and TRAFFIC_ADMIN_PASSWORD in the environment or .env.")

    results: list[dict] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport=VIEWPORT, device_scale_factor=1)
        page.set_default_timeout(8_000)
        try:
            response = page.goto(args.url, wait_until="domcontentloaded", timeout=45_000)
            if response is None or response.status >= 400:
                raise RuntimeError(f"Navigation returned HTTP {response.status if response else 'no response'}.")
            page.get_by_role("textbox", name="Username").fill(username)
            page.get_by_role("textbox", name="Password").fill(password)
            page.get_by_role("button", name="Sign in to command center").click()
            page.get_by_role("radio", name="Executive Dashboard", exact=True).wait_for()
            page.get_by_role("heading", name="Executive Dashboard", exact=True).wait_for()
        except Exception as exc:
            browser.close()
            results = [
                {"page": page_name, "filename": filename, "status": "Failed",
                 "details": f"Dashboard/login verification failed: {type(exc).__name__}: {exc}"}
                for filename, page_name in CAPTURES
            ]
            write_report(results, "Server responded, but login/dashboard verification failed.")
            print(f"Login/dashboard verification failed: {exc}")
            return 1

        for filename, page_name in CAPTURES:
            destination = SCREENSHOT_DIR / filename
            try:
                page.get_by_role("radio", name=page_name, exact=True).check(force=True)
                page.get_by_role("heading", name=page_name, exact=True).wait_for()
                page.get_by_text("SYSTEM AVAILABLE", exact=False).wait_for(state="visible")
                page.wait_for_timeout(900)
                page.screenshot(path=str(destination), full_page=False, animations="disabled")
                if not destination.is_file() or destination.stat().st_size < 10_000:
                    raise RuntimeError("Screenshot was not saved or appears empty.")
                results.append({
                    "page": page_name,
                    "filename": filename,
                    "status": "Captured",
                    "details": f"1920x1080 viewport; {destination.stat().st_size:,} bytes",
                })
                print(f"Captured {page_name}: {destination}")
            except Exception as exc:
                results.append({
                    "page": page_name,
                    "filename": filename,
                    "status": "Failed",
                    "details": f"{type(exc).__name__}: {exc}",
                })
                print(f"Failed {page_name}: {type(exc).__name__}: {exc}")

        browser.close()

    write_report(results, "Healthy (HTTP 200, Streamlit health endpoint returned ok)")
    captured = sum(item["status"] == "Captured" for item in results)
    print(f"Finished: {captured}/{len(results)} screenshots captured.")
    return 0 if captured == len(results) else 2


if __name__ == "__main__":
    raise SystemExit(main())
