# LPA Project: Real-Time Unified Vision (UV) Workplace Safety Monitor

An enterprise-ready, multi-threaded Edge AI safety surveillance system designed for industrial, logistics, and construction environments. This system ingests multiple live camera feeds (CCTV/RTSP/IP streams) simultaneously, performs parallel object detection to verify safety gear compliance (Helmets/Masks), monitors virtual "Danger Zones," and triggers real-time alerts via a Telegram bot with visual evidence.

---

## 🔥 Key Features

* **Unified Vision (UV) Architecture:** Multi-threaded pipeline capable of processing multiple camera streams concurrently without UI freezing or frame-drop lag.
* **Custom Customization:** Finetuned using a Transfer Learning approach on lightweight edge-optimized architectures (YOLOv8) to track custom labels (`with_helmet`, `without_both`, etc.).
* **Dynamic Geofencing (Danger Zones):** Employs spatial mapping layers to trigger alerts *only* when safety violations overlap with defined high-risk polygons.
* **Smart Alert Mitigation:** Integrated cooldown logic ensures site managers receive unique incident snapshots rather than spam notifications.
* **Hardware Agnostic & Deployable:** Optimized configuration ready for deployment via ONNX weights or Docker containment containers for industrial mini-PCs.

---

## 🛠️ System Architecture & Tech Stack

* **Language:** Python 3.10+
* **Core Frameworks:** OpenCV (Ingestion/Drawing), Ultralytics YOLOv8 (Inference), Requests (API integration)
* **Threading Engine:** Python Native `threading` module for isolated camera buffering.
* **Alert Channel:** Telegram Bot API Engine.

---

## 🚀 Setup & Execution Process

Follow these steps sequentially to configure the workspace and launch the system.

### Phase 1: Environment Initialization
Navigate to your project root folder, build an isolated virtual environment, and activate it:

```bash
# Create environment
python -m venv uv_env

# Activate environment (Windows)
uv_env\Scripts\activate

# Activate environment (macOS/Linux)
source uv_env/bin/activate

```

### Phase 2: Dependency Deployment

Upgrade the package installer and deploy the required execution binaries:

```bash
pip install --upgrade pip
pip install ultralytics opencv-python requests

```

### Phase 3: Hardware Verification (Sanity Check)

Ensure your model weights (`best.pt`) are placed inside the root directory. Test live frame reading using the native CLI framework:

```bash
yolo predict model=best.pt source=0 imgsz=640 conf=0.5 show=True

```

### Phase 4: Model Edge Optimization (Recommended)

To drastically lower hardware utilization across multiple concurrent streams, compile your PyTorch weights into an optimized ONNX format:

```bash
yolo export model=best.pt format=onnx imgsz=640 dynamic=True

```

### Phase 5: Telegram Bot Configuration

1. Message `@BotFather` on Telegram, initialize a `/newbot`, and copy the provided **HTTP API Token**.
2. Start the bot locally, then query `@userinfobot` to retrieve your target **Chat ID**.
3. Insert these parameters directly into your script environment variables.

### Phase 6: System Execution

Run your custom multi-threaded Unified Vision execution script:

```bash
python safety_monitor.py

```

*(Press `q` inside any active window console to gracefully flush buffers and terminate the pipeline).*

---

## 📊 Industrial Value Proposition (For Startups)

1. **Zero Cloud Infrastructure Dependencies:** Localized processing at the edge keeps facility data private and completely eliminates expensive monthly cloud computation costs.
2. **Backwards Compatibility:** Plugs directly into pre-installed network cameras via RTSP configurations—no specialized hardware swaps needed.
3. **Automated Audit Logging:** Saves incident frames and structures local event telemetry history (`.csv`), simplifying workplace safety compliance reports.

```

---

### 💡 Pro Tip for Uploading
If you are planning to host this on GitHub, make sure to add a `.gitignore` file in your directory containing the following lines so you don't accidentally upload large virtual environment files or your private tokens:
```text
uv_env/
*.pt
*.onnx
violation.jpg
safety_logs.csv
__pycache__/