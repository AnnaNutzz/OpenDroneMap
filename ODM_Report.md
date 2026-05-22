# OpenDroneMap (ODM) — Research Report

**Prepared by:** Askah  
**Date:** 24 March 2026  
**Subject:** Research on OpenDroneMap — Running ODM via Python

---

## 1. Overview

**OpenDroneMap (ODM)** is an open-source command-line toolkit for processing aerial drone imagery. It transforms simple 2D drone photographs into geospatial products used in surveying, agriculture, construction, and environmental monitoring.

- **Repository:** https://github.com/OpenDroneMap/ODM  
- **Website:** https://opendronemap.org  
- **License:** AGPL-3.0 (Free & Open Source)  
- **Platforms:** Windows, macOS, Linux

### What ODM Produces

| Output | Format | Use Case |
|--------|--------|----------|
| Georeferenced Orthophotos | GeoTIFF (`.tif`) | 2D map overlays, land surveys |
| Digital Surface Model (DSM) | GeoTIFF (`.tif`) | Elevation analysis, volumetrics |
| Digital Terrain Model (DTM) | GeoTIFF (`.tif`) | Terrain analysis (bare earth) |
| Classified Point Clouds | LAZ (`.laz`) | 3D spatial analysis |
| 3D Textured Models | OBJ / PLY | Visual inspections, presentations |

---

## 2. The OpenDroneMap Ecosystem

ODM is part of a broader open-source ecosystem:

| Component | Description |
|-----------|------------|
| **ODM** | Core processing engine (command-line) |
| **NodeODM** | Lightweight REST API server wrapping ODM |
| **PyODM** | Official Python SDK (connects to NodeODM) |
| **WebODM** | Full web interface with visualization & storage |
| **CloudODM** | Command-line tool for cloud-based processing |
| **ClusterODM** | Horizontal scaling / load balancing |

---

## 3. Running ODM via Python

### 3.1 Recommended Approach: PyODM SDK

PyODM is the official **Python SDK** that communicates with a NodeODM processing server over REST API. This is the cleanest way to integrate ODM into a Python workflow.

**Prerequisites:**
1. Docker installed and running
2. NodeODM server started via Docker
3. PyODM Python package installed

**Setup Commands:**
```bash
# Step 1: Start NodeODM processing server
docker run -ti -p 3000:3000 opendronemap/nodeodm

# Step 2: Install PyODM
pip install -U pyodm
```

**Python Script:**
```python
import os
from pyodm import Node, exceptions

# Connect to the NodeODM processing server
node = Node("localhost", 3000)

try:
    # Upload drone images and start processing
    task = node.create_task(
        ['images/DJI_0001.jpg', 'images/DJI_0002.jpg', '...'],
        {
            'dsm': True,                   # Digital Surface Model
            'dtm': True,                   # Digital Terrain Model
            'orthophoto-resolution': 4,    # 4 cm/pixel
        }
    )

    # Wait for processing to complete
    task.wait_for_completion()

    # Download all results
    task.download_assets("./results")
    print("Results saved:", os.listdir("./results"))

except exceptions.NodeConnectionError as e:
    print(f"Cannot connect to NodeODM: {e}")
except exceptions.TaskFailedError as e:
    print(f"Processing failed: {e}")
```

**Key API Methods:**

| Method | Purpose |
|--------|---------|
| `Node(host, port)` | Connect to NodeODM server |
| `node.create_task(files, options)` | Upload images and start processing |
| `task.wait_for_completion()` | Block until processing finishes |
| `task.download_assets(path)` | Download all output files |
| `task.info()` | Check task status and metadata |
| `task.cancel()` | Cancel a running task |
| `task.restart(options)` | Re-run with different parameters |

### 3.2 Alternative: Docker via subprocess

For simpler use cases without the SDK:

```python
import subprocess

dataset_path = r"C:\Users\youruser\datasets\project"

subprocess.run([
    "docker", "run", "-ti", "--rm",
    "-v", f"{dataset_path}:/datasets/project",
    "opendronemap/odm",
    "--project-path", "/datasets", "project",
    "--dsm", "--orthophoto-resolution", "2"
])
```

### 3.3 Alternative: Windows Native Install

ODM can also be installed natively on Windows via the installer from the [GitHub Releases](https://github.com/OpenDroneMap/ODM/releases) page, and invoked from Python using `subprocess`.

---

## 4. Output Structure

After processing completes, results are organized as follows:

```
project/
├── images/                           # Input drone images
├── opensfm/                          # Structure-from-Motion data
├── odm_meshing/
│   └── odm_mesh.ply                  # 3D mesh
├── odm_texturing/
│   ├── odm_textured_model.obj        # Textured 3D model
│   └── odm_textured_model_geo.obj    # Georeferenced 3D model
├── odm_georeferencing/
│   └── odm_georeferenced_model.laz   # Point cloud
└── odm_orthophoto/
    └── odm_orthophoto.tif            # Orthophoto map
```

**Recommended viewers:** QGIS (GeoTIFFs), CloudCompare (point clouds), MeshLab (3D models).

---

## 5. Key Features

- **GPU Acceleration** — CUDA-based SIFT feature extraction (~2x faster with NVIDIA GPUs)
- **Video Support** — Automatically extracts frames from `.mp4`, `.mov` files (v3.0.4+)
- **SRT Support** — GPS metadata from subtitle files for geotagging video frames
- **GCP Support** — Ground Control Points for improved georeferencing accuracy
- **Fully configurable** — 50+ processing parameters available

---

## 6. Summary

| Aspect | Details |
|--------|---------|
| **Best Python integration** | PyODM SDK + NodeODM (Docker) |
| **Minimum setup** | Docker + `pip install pyodm` |
| **Input** | JPEG/TIFF/DNG drone images (or video files) |
| **Output** | Orthophotos, DEMs, point clouds, 3D models |
| **Processing** | Fully automated, configurable via options |
| **Cost** | Free and open source |

ODM provides a production-ready, scriptable pipeline for drone image processing that can be fully controlled from Python, making it suitable for integration into existing geospatial workflows and automated processing pipelines.

---

*References:*  
- *https://github.com/OpenDroneMap/ODM*  
- *https://docs.opendronemap.org*  
- *https://pyodm.readthedocs.io*  
- *https://github.com/OpenDroneMap/PyODM*
