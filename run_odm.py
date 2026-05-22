"""
OpenDroneMap (ODM) Processing Script
=====================================
Processes drone images into orthophotos, DEMs, 3D models, and point clouds.

Prerequisites:
    1. Docker Desktop running
    2. NodeODM started:  docker run -d -p 3000:3000 --name nodeodm opendronemap/nodeodm
    3. PyODM installed:  pip install pyodm

Usage:
    1. Place your drone images (JPG/TIFF/DNG) inside an 'images' folder
    2. Update IMAGE_FOLDER below to point to that folder
    3. Run:  python run_odm.py
"""

import os
import glob
from pyodm import Node, exceptions


# ===================== CONFIGURATION =====================
NODEODM_HOST = "localhost"
NODEODM_PORT = 3000

# Path to folder containing drone images (JPG, TIFF, or DNG)
IMAGE_FOLDER = r"D:\Internship related\GJ-Map Solutions\opendronemap\odm_data_aukerman\images"

# Where to save the results
OUTPUT_FOLDER = r"D:\Internship related\GJ-Map Solutions\opendronemap\odm_data_aukerman\results"

# Max images to process (reduce if running out of memory)
MAX_IMAGES = 25

# Processing options (adjust as needed)
OPTIONS = {
    "dsm": True,                    # Digital Surface Model
    "dtm": True,                    # Digital Terrain Model
    "orthophoto-resolution": 5,     # cm/pixel (lower = higher quality, slower)
}
# =========================================================


def find_images(folder):
    """Find all supported image files in the given folder."""
    extensions = ["*.jpg", "*.jpeg", "*.tif", "*.tiff", "*.dng", "*.png"]
    images = []
    for ext in extensions:
        images.extend(glob.glob(os.path.join(folder, ext)))
        images.extend(glob.glob(os.path.join(folder, ext.upper())))
    return sorted(set(images))


def main():
    # 1. Find images
    print(f"Looking for images in: {IMAGE_FOLDER}")
    images = find_images(IMAGE_FOLDER)

    if len(images) < 2:
        print(f"ERROR: Found only {len(images)} image(s). ODM needs at least 2 images.")
        print("Please place your drone images in the folder and try again.")
        return

    print(f"Found {len(images)} images")

    # Limit images to avoid out-of-memory errors
    if MAX_IMAGES and len(images) > MAX_IMAGES:
        step = len(images) // MAX_IMAGES
        images = images[::step][:MAX_IMAGES]
        print(f"Using {len(images)} images (limited to MAX_IMAGES={MAX_IMAGES} for memory safety)")

    # 2. Connect to NodeODM
    print(f"\nConnecting to NodeODM at {NODEODM_HOST}:{NODEODM_PORT}...")
    try:
        node = Node(NODEODM_HOST, NODEODM_PORT)
        info = node.info()
        print(f"Connected! NodeODM version: {info.version}, Engine: {info.engine}")
    except exceptions.NodeConnectionError:
        print("ERROR: Cannot connect to NodeODM!")
        print("Make sure Docker is running and NodeODM is started:")
        print("  docker run -d -p 3000:3000 --name nodeodm opendronemap/nodeodm")
        return

    # 3. Create and start the processing task
    print(f"\nUploading {len(images)} images and starting processing...")
    print(f"Options: {OPTIONS}")

    try:
        task = node.create_task(
            images,
            OPTIONS,
            name="ODM Processing Task"
        )
        print(f"Task created! UUID: {task.uuid}")

        # 4. Wait for processing (this can take a while)
        print("\nProcessing... (this may take several minutes to hours depending on image count)")
        print("You can also monitor progress at: http://localhost:3000\n")

        task.wait_for_completion()

        # 5. Download results
        task_info = task.info()
        print(f"\n{'='*50}")
        print(f"Task completed successfully!")
        print(f"Processing time: {task_info.processing_time / 1000:.0f} seconds")
        print(f"Images processed: {task_info.images_count}")
        print(f"{'='*50}")

        os.makedirs(OUTPUT_FOLDER, exist_ok=True)
        print(f"\nDownloading results to: {OUTPUT_FOLDER}")
        task.download_assets(OUTPUT_FOLDER)

        print(f"\nResults saved! Contents:")
        for item in os.listdir(OUTPUT_FOLDER):
            item_path = os.path.join(OUTPUT_FOLDER, item)
            if os.path.isdir(item_path):
                print(f"  📁 {item}/")
            else:
                size_mb = os.path.getsize(item_path) / (1024 * 1024)
                print(f"  📄 {item} ({size_mb:.1f} MB)")

        print("\nOpen results with:")
        print("  - Orthophoto (.tif) → QGIS")
        print("  - Point Cloud (.laz) → CloudCompare")
        print("  - 3D Model (.obj)   → MeshLab")

    except exceptions.TaskFailedError as e:
        print(f"\nTask failed: {e}")
        print("\nProcessing log:")
        for line in task.output()[-20:]:
            print(f"  {line}")

    except exceptions.NodeResponseError as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()
