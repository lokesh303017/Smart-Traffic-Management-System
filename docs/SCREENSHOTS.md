# Screenshot Capture

Screenshots in `screenshots/` were captured from the running Streamlit application using Playwright Chromium at a 1920×1080 viewport. The capture report records the local capture time, individual view status, and image sizes.

## Re-capture

1. Start `python -m streamlit run app.py`.
2. Ensure credentials are present in `.env` or `TRAFFIC_ADMIN_USERNAME` / `TRAFFIC_ADMIN_PASSWORD` environment variables.
3. Install Playwright and its browser if not already present:

   ```powershell
   python -m pip install playwright
   python -m playwright install chromium
   ```

4. From the project root, run:

   ```powershell
   python scripts/capture_screenshots.py
   ```

The script checks `/_stcore/health`, signs in, navigates the requested views that exist in the app, continues after individual view failures, writes PNGs and updates `screenshots/screenshot_report.md`. It does not start or terminate the Streamlit server.

## Captured views

See [screenshot_report.md](../screenshots/screenshot_report.md) for all 19 page mappings and statuses. The screenshots show the interface state at capture time; they are not evidence of live traffic, configured model weights, or system accuracy.
