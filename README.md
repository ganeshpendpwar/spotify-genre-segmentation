# ⚡ NEURAL AURA // Unsupervised Audio Segmentation & Discovery Engine

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-v1.0-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](https://opensource.org/licenses/MIT)

> **NEURAL AURA** is an enterprise-grade, full-stack machine learning platform that bypasses metadata tags to recommend music solely by its multi-dimensional acoustic signal architecture. The core uses an unsupervised K-Means model wrapped in a high-performance FastAPI backend and rendered inside an ultra-premium, cinematic Streamlit dashboard interface.

---

## 🧬 Architectural Topology

```text
       [ Raw Spotify Dataset ] ──> ( Detached Preprocessing Layer )
                                                │
                                                ▼
       [ Streamlit UI Dashboard ] <──> [ FastAPI REST API ] <── ( K-Means Core Engine )
     (Netflix-Style Intro Splash)     (Port 8000 Endpoints)      (Optimized Spatial Arrays)