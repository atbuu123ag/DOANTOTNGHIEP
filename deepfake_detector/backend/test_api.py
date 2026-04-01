import requests
import os
from PIL import Image
import json

API_URL = 'http://localhost:5000/api/predict'

def test_prediction(image_path):
    """Test the prediction API with a real image"""
    
    if not os.path.exists(image_path):
        print(f"[ERROR] Image not found: {image_path}")
        return
    
    try:
        # Open and prepare image
        with open(image_path, 'rb') as f:
            files = {'image': f}
            
            print(f"[INFO] Sending image to API: {image_path}")
            
            # Send request
            response = requests.post(API_URL, files=files)
            
            if response.status_code == 200:
                result = response.json()
                label = result['label']
                confidence = result['confidence']
                
                print(f"[SUCCESS] Prediction result:")
                print(f"  Label: {label}")
                print(f"  Confidence: {confidence:.2%}")
                return result
            else:
                error = response.json()
                print(f"[ERROR] API error: {error.get('error', 'Unknown error')}")
                return None
    
    except requests.exceptions.ConnectionError:
        print("[ERROR] Failed to connect to server. Make sure backend is running on port 5000")
    except Exception as e:
        print(f"[ERROR] Test failed: {e}")

def test_health_check():
    """Test server health"""
    try:
        response = requests.get('http://localhost:5000/api/health')
        if response.status_code == 200:
            print("[SUCCESS] Server is running and healthy")
            return True
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to server")
    except Exception as e:
        print(f"[ERROR] Health check failed: {e}")
    
    return False

if __name__ == '__main__':
    print("========================================")
    print("Deepfake Detection API Test")
    print("========================================")
    print()
    
    # Test health
    print("1. Testing server health...")
    if not test_health_check():
        print("\nMake sure to start the backend server first:")
        print("  python backend/app.py")
        exit(1)
    
    print()
    print("2. Testing prediction with sample image...")
    
    # Try to find a sample image in Dataset folder
    dataset_path = '../Dataset'
    sample_image = None
    
    for root, dirs, files in os.walk(dataset_path):
        for file in files:
            if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                sample_image = os.path.join(root, file)
                break
        if sample_image:
            break
    
    if sample_image:
        test_prediction(sample_image)
    else:
        print("[WARNING] No sample images found in Dataset folder")
        print("[INFO] To test with your own image, modify this script with your image path")
