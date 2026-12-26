# YouTube Downloader Web App (Python, Docker & Kubernetes)

A lightweight web application built with **Python (Flask)** and **`yt-dlp`** that downloads YouTube videos as **MP4** or extracts audio as **MP3**, containerized with **Docker**, and deployed on a **Kubernetes (Minikube)** cluster.

---

## 1. Architecture Overview

* **Backend & Web UI:** Python 3.11 with Flask (`app.py`) serving an HTML form and streaming downloaded files directly to the browser.
* **Media Engine:** `yt-dlp[default]` (including `yt-dlp-ejs`), **FFmpeg** for MP3 audio extraction and MP4 muxing, and **Deno** for solving YouTube's external JavaScript player challenges.
* **Containerization:** Slim Debian-based Docker image (`yt-downloader:1.0`) exposing port `5000`.
* **Orchestration:** Kubernetes `Deployment` managing the application pod and a `NodePort` `Service` exposing the web interface externally.

---

## 2. Project Structure

```text
yt-downloader/
├── app.py              # Flask web application & yt-dlp logic
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container build instructions (Python + FFmpeg + Deno)
├── k8s.yaml            # Kubernetes Deployment and Service manifests
└── README.md           # Project documentation

