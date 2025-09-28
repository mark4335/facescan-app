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

## Online Face Lookup (Face++)

You can use the Face++ API to look up faces online. You need to sign up at https://www.faceplusplus.com/ and create a FaceSet, then set these environment variables:

- `FACEPP_API_KEY`
- `FACEPP_API_SECRET`
- `FACEPP_FACESET_TOKEN`

### Usage

```bash
python facescan_online.py <image_path>
```

The script will detect faces and send the image to Face++ for online lookup. The API response will be printed in the terminal.