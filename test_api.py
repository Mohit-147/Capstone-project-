# Quick API Test Script
# Run this to test the backend endpoints

import requests
import json

BASE_URL = "http://localhost:5000"

def test_health():
    """Test health endpoint"""
    print("\n=== Testing Health Endpoint ===")
    response = requests.get(f"{BASE_URL}/health")
    print(json.dumps(response.json(), indent=2))

def test_chat(message):
    """Test chat endpoint"""
    print(f"\n=== Testing Chat: '{message}' ===")
    response = requests.post(f"{BASE_URL}/api/chat", json={"message": message})
    result = response.json()
    print(f"Response: {result['response'][:100]}...")
    print(f"Type: {result['type']}")

def test_programmes():
    """Test programmes endpoint"""
    print("\n=== Testing Programmes Endpoint ===")
    response = requests.get(f"{BASE_URL}/api/programmes")
    programmes = response.json()
    print(f"Number of programmes: {len(programmes)}")
    for prog in programmes:
        print(f"- {prog['name']}")

def test_general_info():
    """Test general info endpoint"""
    print("\n=== Testing General Info Endpoint ===")
    response = requests.get(f"{BASE_URL}/api/general-info")
    info = response.json()
    print(json.dumps(info, indent=2))

def test_faqs():
    """Test FAQs endpoint"""
    print("\n=== Testing FAQs Endpoint ===")
    response = requests.get(f"{BASE_URL}/api/faqs")
    faqs = response.json()
    print(f"Number of FAQs: {len(faqs)}")
    for faq in faqs[:3]:
        print(f"Q: {faq['q']}")
        print(f"A: {faq['a'][:50]}...")
        print()

if __name__ == "__main__":
    print("Starting API Tests...")
    
    try:
        # Test all endpoints
        test_health()
        test_chat("What courses do you offer?")
        test_chat("What's the eligibility?")
        test_chat("Tell me about placement")
        test_programmes()
        test_general_info()
        test_faqs()
        
        print("\n✅ All tests completed successfully!")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to backend at", BASE_URL)
        print("Make sure the backend is running: python main.py")
    except Exception as e:
        print(f"\n❌ Error: {e}")
