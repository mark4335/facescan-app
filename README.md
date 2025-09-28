# facescan-app
## Face Scan App (Python)

This is a simple command-line face scan app using OpenCV.

### Setup

1. Install Python 3 (if not already installed).
2. Install OpenCV:
	```bash
	pip install opencv-python
	```

### Usage

Run the app with an image file:

```bash
python facescan.py <image_path>
```

Example:

```bash
python facescan.py sample.jpg
```

The app will display the image with detected faces highlighted.

---

## Online Face Lookup (Bing Visual Search)

You can use the Bing Visual Search API to look up faces and find related web/social media pages. You need to sign up for a free Azure account and get a Bing Visual Search API key:

- https://portal.azure.com/

Set the environment variable:

- `BING_VISUAL_SEARCH_KEY`

### Usage

```bash
# Scan faces from camera
python facescan_online.py -c

# Scan faces from image
python facescan_online.py -i <image_path>

# Scan faces from video
python facescan_online.py -v <video_path>
```

The script will detect faces and, for images, send the image to Bing Visual Search. Related web pages (including social media) will be printed in the terminal for image scans.