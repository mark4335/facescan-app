
import requests
import cv2
import sys
import os

# Load the pre-trained Haar Cascade classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

BING_API_KEY = os.getenv('BING_VISUAL_SEARCH_KEY')
BING_SEARCH_URL = 'https://api.bing.microsoft.com/v7.0/images/visualsearch'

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

def lookup_face_bing(image_path):
    if not BING_API_KEY:
        print("Bing Visual Search API key not set. Please set BING_VISUAL_SEARCH_KEY as an environment variable.")
        return
    headers = {
        'Ocp-Apim-Subscription-Key': BING_API_KEY
    }
    with open(image_path, 'rb') as f:
        files = {'image': f}
        response = requests.post(BING_SEARCH_URL, headers=headers, files=files)
        if response.status_code == 200:
            print("Bing Visual Search API response:")
            data = response.json()
            # Print related web pages (social media, etc.)
            for tag in data.get('tags', []):
                for action in tag.get('actions', []):
                    if action.get('actionType') == 'PagesIncluding':
                        print("Related web pages:")
                        for item in action.get('data', []):
                            print(f"- {item.get('name')}: {item.get('hostPageUrl')}")
        else:
            print(f"Error: {response.status_code}")
            print(response.text)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python facescan_online.py <image_path>")
        sys.exit(1)
    image_path = sys.argv[1]
    detect_faces(image_path)
    lookup_face_bing(image_path)
