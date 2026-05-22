# Presentation Outline: Drone Imagery Processing Pipeline (ODM)

---

## Slide 1: Title Slide

**Title:** Automated Drone Imagery Processing using OpenDroneMap (ODM)
**Subtitle:** End-to-end pipeline for geospatial asset generation
**Presenter:** Ahana Kaur
**Date:** 27th March 2026

---

## Slide 2: Project Objective

**Heading:** The Goal

- **Context:** Expand our geospatial capabilities from satellite imagery (Sentinel-2) to ultra-high-resolution drone imagery.
- **Objective:** Build a scalable, automated pipeline to convert 2D drone photos into industry-standard 3D/2D geospatial products.
- **Why OpenDroneMap (ODM)?**
  - Open-source and free (no licensing costs like Pix4D).
  - Production-ready and highly customizable via API.
  - Can be fully automated using Python.

---

## Slide 3: What does ODM produce?

**Heading:** Geospatial Outputs Generated
_(Visual Suggestion: Show a 2x2 grid with icons for each output type)_

1. **Orthophotos (.tif):**
   - Georeferenced, distortion-free 2D maps.
   - Ideal for crop monitoring and distance measurements.
2. **Digital Surface/Terrain Models (DSM/DTM - .tif):**
   - Elevation data for terrain analysis and volumetric calculations.
3. **Classified Point Clouds (.laz):**
   - 3D spatial data used for structural analysis.
4. **3D Textured Models (.obj / .glb):**
   - Realistic 3D meshes for visual inspections and client presentations.

---

## Slide 4: System Architecture

**Heading:** Pipeline Architecture
_(Visual Suggestion: A simple flowchart)_
**Raw Drone Images (JPG/TIFF)**
⬇️
**Python Automation Script (`run_odm.py`)**
⬇️ _(via PyODM REST API)_
**NodeODM Server (Docker Container)**
⬇️ _(Photogrammetry Engine)_
**Output Assets (Orthos, DEMs, 3D Models)**

- **Key Tech Stack:** Docker, Python (PyODM), NodeODM, OpenSfM.

---

## Slide 5: Implementation Details

**Heading:** How We Built It

- **NodeODM via Docker:** Deployed a local server to handle the heavy photogrammetry lifting without cluttering the host OS.
- **Python Integration (PyODM):**
  - Wrote a custom script (`run_odm.py`) to automatically ingest raw images.
  - Parameters configured: `dsm=True`, `dtm=True`, `orthophoto-resolution=5cm/px`.
- **Resource Management (Crucial Step):**
  - ODM is highly memory-intensive.
  - Configured WSL2 to allocate 12GB RAM to Docker to prevent Out-Of-Memory (OOM) errors during the dense matching phase.

---

## Slide 6: Proof of Concept Results

**Heading:** Successful Test Run (Aukerman Dataset)

- **Dataset:** 25 high-resolution drone images (downsampled from 77 for local hardware safety).
- **Processing Time:** ~15-30 minutes locally.
- **Outcome:** Successfully generated all targeted outputs with accurate georeferencing.
- _(Visual Suggestion: Take a screenshot of the output folder showing the `.tif`, `.laz`, and `.obj` files)._

---

## Slide 7: Current Limitations & Hardware Bottlenecks

**Heading:** Local Processing Constraints

- **The Bottleneck:** Photogrammetry requires massive RAM. Processing 100+ high-res images locally (on 16GB RAM) results in memory failures.
- **Workarounds used:** Sub-sampled the dataset to 25 images to prove the pipeline works end-to-end.
- **Conclusion:** The local proof-of-concept is **100% functional and verified**, but local hardware limits the scale.

---

## Slide 8: Next Steps & Scaling Up

**Heading:** Path to Production

1. **Cloud Compute Deployment:**
   - Migrate the NodeODM Docker container to a cloud instance (AWS/GCP) with ample RAM (32GB+).
2. **ClusterODM (Optional):**
   - Implement horizontal scaling by linking multiple processing nodes for massive datasets.
3. **Integration with Crop Delineation:**
   - Feed the ultra-high-res ODM orthophotos into our existing U-Net model to dramatically improve field boundary accuracy (solving our "complex corners" issue on Sentinel-2 data).

---

## Slide 9: Q&A

**Heading:** Thank You

- Open floor for questions.
