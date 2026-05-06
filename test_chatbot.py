#!/usr/bin/env python
"""Test script for the chatbot backend"""

import json
import urllib.request
import sys

def test_health():
    """Test the health endpoint"""
    print("\n=== Testing Health Endpoint ===")
    try:
        with urllib.request.urlopen('http://localhost:5000/health') as response:
            data = json.loads(response.read().decode())
            print("✅ Health Check: SUCCESS")
            print(json.dumps(data, indent=2))
            return True
    except Exception as e:
        print(f"❌ Health Check: FAILED - {e}")
        return False

def test_chat():
    """Test the chat endpoint"""
    print("\n=== Testing Chat Endpoint ===")
    test_messages = [
        "hello",
        "tell me about programmes",
        "what is the eligibility?",
        "what about placements?"
    ]
    
    for msg in test_messages:
        try:
            url = 'http://localhost:5000/api/chat'
            data = json.dumps({'message': msg}).encode('utf-8')
            req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='POST')
            
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode())
                print(f"\n📝 Message: {msg}")
                print(f"🤖 Response: {result['response'][:100]}...")
                print(f"✅ Status: {result['status']}")
        except Exception as e:
            print(f"❌ Error testing '{msg}': {e}")
            return False
    
    return True

if __name__ == '__main__':
    print("🤖 SVSU Chatbot Backend - API Test Suite")
    print("=" * 50)
    
    health_ok = test_health()
    
    if health_ok:
        chat_ok = test_chat()
        if chat_ok:
            print("\n" + "=" * 50)
            print("✅ ALL TESTS PASSED - Backend is working!")
            print("=" * 50)
            sys.exit(0)
    
    print("\n" + "=" * 50)
    print("❌ TESTS FAILED - Check your backend server")
    print("=" * 50)
    sys.exit(1)
