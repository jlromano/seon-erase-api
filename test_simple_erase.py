#!/usr/bin/env python3
"""
Simple test to debug SEON Erase API
"""

import requests
import json
import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_KEY = os.getenv("SEON_API_KEY", "")
BASE_URL = os.getenv("SEON_BASE_URL", "https://api.seon.io")
ENDPOINT = f"{BASE_URL}/SeonRestService/erase-api/v2"

def test_minimal_request():
    """Test with absolute minimum required parameters"""
    
    # Try different domain formats - starting with empty domains as suggested
    test_cases = [
        {
            "name": "Test 1: Empty domain list with single email",
            "payload": {
                "domains": [],
                "emails": [os.getenv("TEST_EMAIL_1", "test@example.com")]
            }
        },
        {
            "name": "Test 2: Empty domain list with both emails",
            "payload": {
                "domains": [],
                "emails": [
                    os.getenv("TEST_EMAIL_1", "test1@example.com"),
                    os.getenv("TEST_EMAIL_2", "test2@example.com")
                ]
            }
        },
        {
            "name": "Test 3: No domains field at all, just emails",
            "payload": {
                "emails": [os.getenv("TEST_EMAIL_1", "test@example.com")]
            }
        }
    ]
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": API_KEY
    }
    
    for test in test_cases:
        print(f"\n{'='*60}")
        print(f"🧪 {test['name']}")
        print(f"{'='*60}")
        print(f"Payload: {json.dumps(test['payload'], indent=2)}")
        
        try:
            response = requests.post(
                ENDPOINT,
                json=test['payload'],
                headers=headers,
                timeout=30
            )
            
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 200:
                print("✅ SUCCESS!")
                result = response.json()
                if 'request_id' in result:
                    print(f"Request ID: {result['request_id']}")
                return True
                
        except Exception as e:
            print(f"Error: {e}")
    
    return False

def test_with_authorization_header():
    """Test with Authorization header instead of X-API-KEY"""
    
    print(f"\n{'='*60}")
    print(f"🧪 Test with Authorization Bearer header")
    print(f"{'='*60}")
    
    payload = {
        "domains": [os.getenv("SEON_DOMAIN", "FRAUD")],
        "emails": [os.getenv("TEST_EMAIL_1", "test@example.com")]
    }
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    print(f"Payload: {json.dumps(payload, indent=2)}")
    
    try:
        response = requests.post(
            ENDPOINT,
            json=payload,
            headers=headers,
            timeout=30
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ SUCCESS with Authorization header!")
            return True
            
    except Exception as e:
        print(f"Error: {e}")
    
    return False

if __name__ == "__main__":
    print("🔍 SEON Erase API Debug Test")
    print("="*60)
    
    if not API_KEY:
        print("\n⚠️  WARNING: No API key configured!")
        print("Please set SEON_API_KEY in your .env file")
        sys.exit(1)
    
    # Test minimal requests
    if not test_minimal_request():
        # If X-API-KEY doesn't work, try Authorization header
        test_with_authorization_header()