import requests
import cv2
import sys
import os

# Load the pre-trained Haar Cascade classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

FACEPP_API_KEY = os.getenv('FACEPP_API_KEY')
FACEPP_API_SECRET = os.getenv('FACEPP_API_SECRET')
FACEPP_SEARCH_URL = 'https://api-us.faceplusplus.com/facepp/v3/search'
FACEPP_FACESET_TOKEN = os.getenv('FACEPP_FACESET_TOKEN')  # You need to create a faceset on Face++

def detect_faces(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        sys.exit(1)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    print(f"Found {len(faces)} face(s)")
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    cv2.imshow('Face Scan Result', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return faces, img

def lookup_face_online(image_path):
    if not FACEPP_API_KEY or not FACEPP_API_SECRET or not FACEPP_FACESET_TOKEN:
        print("Face++ API credentials not set. Please set FACEPP_API_KEY, FACEPP_API_SECRET, and FACEPP_FACESET_TOKEN as environment variables.")
        return
    with open(image_path, 'rb') as f:
        files = {'image_file': f}
        data = {
            'api_key': FACEPP_API_KEY,
            'api_secret': FACEPP_API_SECRET,
            'faceset_token': FACEPP_FACESET_TOKEN
        }
        response = requests.post(FACEPP_SEARCH_URL, data=data, files=files)
        if response.status_code == 200:
            print("Face++ API response:")
            print(response.json())
        else:
            print(f"Error: {response.status_code}")
            print(response.text)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python facescan_online.py <image_path>")
        sys.exit(1)
    image_path = sys.argv[1]
    detect_faces(image_path)
    lookup_face_online(image_path)
