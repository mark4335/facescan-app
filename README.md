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
python facescan_online.py <image_path>
```

The script will detect faces and send the image to Bing Visual Search. Related web pages (including social media) will be printed in the terminal.