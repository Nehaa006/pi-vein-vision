# Standalone Vein Detector Live Stream (Raspberry Pi 5) 🩸📷

A fully standalone, real-time edge application for subcutaneous vein visualization and contrast enhancement. This system runs completely on a **Raspberry Pi 5**, capturing live video from a connected camera module, processing the frames locally on-the-fly using OpenCV to isolate blood vessels, and broadcasting the processed feed to a localized web server.

No external computers, cloud servers, or secondary laptops are required—everything from capture to processing and hosting happens directly on the Pi 5 hardware.

---

## ✨ Features
* **100% Standalone Edge Execution:** The entire camera capture, image processing, and web streaming pipeline run on a single Raspberry Pi 5 node.
* **Real-time Local Processing:** Captures video frames using a background thread and processes them with minimal latency using optimized local computer vision techniques.
* **CLAHE Enhancement:** Employs Contrast Limited Adaptive Histogram Equalization (CLAHE) to boost regional image contrast, making hidden vein structures clearly visible against surrounding skin.
* **Web-Based Viewer Interface:** Serves a lightweight multi-part JPEG video stream accessible by any smartphone, tablet, or monitor connected to the same local network.

---

## 🛠️ Hardware Requirements
* **Computing Unit:** Raspberry Pi 5 (Standalone).
* **Sensory Input:** Sony IMX219 Sensor (Raspberry Pi Camera Module v2).
  > **🧠 Hardware Optimization Note:** The IMX219 sensor provides excellent pixel density for tracking surface veins. For optimal results, use the **NoIR version** (No Infrared filter) paired with an external 850nm Near-Infrared (NIR) LED light source. Because deoxygenated hemoglobin absorbs near-infrared light significantly more than surrounding tissue, it creates highly visible dark shadows for the Pi 5 to process.

---

## 📦 Software Dependencies

Since everything runs locally on your Pi 5, open the terminal on your Raspberry Pi and install the following core components:

### 1. System Camera Driver
Your Raspberry Pi 5 must support `rpicam-vid`. This utility comes pre-installed on standard Raspberry Pi OS (Bookworm) versions that support the modern `libcamera` backend stack.

### 2. Python Packages
Install the required packages using the terminal:
```bash
pip install Flask opencv-python-headless numpy
