#!/usr/bin/env python3
"""
Test different domain variations to find the correct format
"""

import requests
import json
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_KEY = os.getenv("SEON_API_KEY", "")
BASE_URL = os.getenv("SEON_BASE_URL", "https://api.seon.io")
ENDPOINT = f"{BASE_URL}/SeonRestService/erase-api/v2"

def test_domain_variations():
    """Test with different domain variations"""
    
    # Possible domain formats SEON might expect
    domain_variations = [
        [os.getenv("SEON_DOMAIN", "FRAUD")],  # From environment
        ["FRAUD"],  # Default domain
        ["verifymyage"],  # Simple name
        ["VerifyMyAge"],  # Capitalized
        ["verifymyage.com"],  # Full domain
        ["www.verifymyage.com"],  # With www
        ["*"],  # Wildcard
        ["all"],  # Keyword
        ["default"],  # Default domain
        ["production"],  # Environment name
    ]
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": API_KEY
    }
    
    print("🔍 Testing Domain Variations")
    print("="*60)
    
    if not API_KEY:
        print("\n⚠️  WARNING: No API key configured!")
        print("Please set SEON_API_KEY in your .env file")
        return None
    
    test_email = os.getenv("TEST_EMAIL_1", "test@example.com")
    
    for domains in domain_variations:
        print(f"\n📝 Testing domain: {domains}")
        
        payload = {
            "domains": domains,
            "emails": [test_email]
        }
        
        try:
            response = requests.post(
                ENDPOINT,
                json=payload,
                headers=headers,
                timeout=30
            )
            
            print(f"   Status: {response.status_code}")
            
            if response.status_code in [200, 201]:
                print(f"   ✅ SUCCESS with domain: {domains[0]}")
                result = response.json()
                print(f"   Response: {json.dumps(result, indent=2)}")
                return domains[0]
            elif response.status_code == 400:
                resp_json = response.json()
                error_code = resp_json.get('error', {}).get('code', '')
                error_msg = resp_json.get('error', {}).get('message', '')
                print(f"   ❌ {error_code}: {error_msg}")
            else:
                print(f"   ❌ Error: {response.text[:100]}")
                
        except Exception as e:
            print(f"   ❌ Exception: {e}")
    
    return None

def test_with_dates():
    """Test with date ranges using different domain formats"""
    
    print("\n\n🔍 Testing with Date Ranges")
    print("="*60)
    
    if not API_KEY:
        print("\n⚠️  WARNING: No API key configured!")
        print("Please set SEON_API_KEY in your .env file")
        return False
    
    # Test with dates in the past (last 7 days)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    test_email = os.getenv("TEST_EMAIL_1", "test@example.com")
    domain = os.getenv("SEON_DOMAIN", "FRAUD")
    
    test_configs = [
        {
            "name": "Empty domains with dates",
            "domains": [],
            "start": start_date.strftime("%Y-%m-%dT%H:%M:%S"),
            "end": end_date.strftime("%Y-%m-%dT%H:%M:%S")
        },
        {
            "name": f"{domain} with dates",
            "domains": [domain],
            "start": start_date.strftime("%Y-%m-%dT%H:%M:%S"),
            "end": end_date.strftime("%Y-%m-%dT%H:%M:%S")
        },
        {
            "name": f"{domain} with ISO dates + Z",
            "domains": [domain],
            "start": start_date.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "end": end_date.strftime("%Y-%m-%dT%H:%M:%SZ")
        }
    ]
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": API_KEY
    }
    
    for config in test_configs:
        print(f"\n📝 {config['name']}")
        
        payload = {
            "domains": config["domains"],
            "emails": [test_email],
            "start": config["start"],
            "end": config["end"]
        }
        
        print(f"   Dates: {config['start']} to {config['end']}")
        
        try:
            response = requests.post(
                ENDPOINT,
                json=payload,
                headers=headers,
                timeout=30
            )
            
            print(f"   Status: {response.status_code}")
            
            if response.status_code in [200, 201]:
                print(f"   ✅ SUCCESS!")
                result = response.json()
                print(f"   Response: {json.dumps(result, indent=2)}")
                return True
            else:
                resp_json = response.json()
                error_code = resp_json.get('error', {}).get('code', '')
                error_msg = resp_json.get('error', {}).get('message', '')
                print(f"   ❌ {error_code}: {error_msg}")
                
        except Exception as e:
            print(f"   ❌ Exception: {e}")
    
    return False

if __name__ == "__main__":
    # First test domain variations
    successful_domain = test_domain_variations()
    
    if successful_domain:
        print(f"\n\n✅ Found working domain: {successful_domain}")
    else:
        print("\n\n❌ No domain variation worked")
        
    # Then test with date ranges
    test_with_dates()