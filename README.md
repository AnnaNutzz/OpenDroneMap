# OpenDroneMap (ODM) Processing

Automated drone imagery processing pipeline using OpenDroneMap (ODM) and the PyODM Python SDK. This tool converts 2D drone images (JPEGs/TIFFs) into high-quality geospatial assets like orthophotos, elevation models, point clouds, and 3D meshes.

## Prerequisites

1. **Docker Desktop** installed and running.
2. **NodeODM Server** running locally in Docker:
   ```bash
   docker run -d -p 3000:3000 --name nodeodm opendronemap/nodeodm
   ```
3. **PyODM Library** installed in your Python environment:
   ```bash
   pip install pyodm
   ```

_Note: For Windows WSL2 users, ODM requires significant RAM. Ensure your `~/.wslconfig` dedicates at least 8GB-12GB to Docker/WSL2 to prevent Out-Of-Memory (OOM) errors during processing._

## How to Run

1. Place your raw drone images (`.jpg`, `.tif`, `.dng`) in a directory (e.g., `odm_data_aukerman/images/`).
2. Update the `IMAGE_FOLDER` and `OUTPUT_FOLDER` paths in `run_odm.py` if needed.
3. Run the processing script:
   ```bash
   python run_odm.py
   ```

The script will automatically upload the images to the local NodeODM server, monitor progress, and download the finished assets.

## Outputs

The pipeline generates the following assets in your specified `OUTPUT_FOLDER`:

- **`odm_orthophoto/`**: Georeferenced Orthophoto map (`.tif`)
- **`odm_dem/`**: Digital Surface Model (`dsm.tif`) and Digital Terrain Model (`dtm.tif`)
- **`odm_texturing/`**: 3D Textured Model (`.obj`, `.glb`)
- **`odm_georeferencing/`**: Classified Point Cloud (`.laz`)
- **`odm_report/`**: PDF quality and processing report

## Recommended Viewers

| Asset                     | Free Viewer Options        |
| ------------------------- | -------------------------- |
| Orthophotos (`.tif`)      | QGIS                       |
| Elevation Models (`.tif`) | QGIS                       |
| Point Clouds (`.laz`)     | CloudCompare               |
| 3D Models (`.obj`/`.glb`) | MeshLab, Windows 3D Viewer |
