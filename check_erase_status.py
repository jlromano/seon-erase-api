#!/usr/bin/env python3
"""
Check the status of SEON Erase API requests
"""

import requests
import json
from datetime import datetime
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_KEY = os.getenv("SEON_API_KEY", "")
BASE_URL = os.getenv("SEON_BASE_URL", "https://api.seon.io")

# Request IDs from our successful erasure requests
# These should be loaded from a database or file in production
REQUEST_IDS = [
    {
        "id": os.getenv("REQUEST_ID_1", "example-request-id-1"),
        "description": "Full Historical Erasure",
        "submitted": "2025-08-20 09:39 UTC"
    },
    {
        "id": os.getenv("REQUEST_ID_2", "example-request-id-2"),
        "description": "7-Day Range Erasure",
        "submitted": "2025-08-20 09:39 UTC"
    }
]

def check_request_status(request_id: str, description: str) -> dict:
    """
    Check the status of a specific erasure request
    
    Args:
        request_id: The request ID to check
        description: Description of the request for logging
        
    Returns:
        Status information from the API
    """
    endpoint = f"{BASE_URL}/SeonRestService/erase-api/v2/{request_id}"
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": API_KEY
    }
    
    print(f"\n{'='*60}")
    print(f"📋 Checking: {description}")
    print(f"Request ID: {request_id}")
    print(f"{'='*60}")
    
    try:
        # Make GET request to check status
        response = requests.get(
            endpoint,
            headers=headers,
            timeout=30
        )
        
        print(f"📥 Status Code: {response.status_code}")
        
        if response.status_code in [200, 201]:
            result = response.json()
            print(f"✅ Successfully retrieved status")
            
            # Parse and display the response
            # Check if the response has data field or is the data directly
            if 'data' in result:
                data = result['data']
            else:
                data = result  # The response is the data itself
                
            print(f"\n📊 Status Details:")
            print(json.dumps(data, indent=2))
            
            # Check for specific status fields
            if 'status' in data:
                status = data['status']
                print(f"\n🔹 Erasure Status: {status}")
                
                if status.upper() == 'COMPLETED':
                    print("✅ Erasure COMPLETED")
                elif status.upper() == 'PENDING':
                    print("⏳ Erasure PENDING")
                elif status.upper() in ['PROCESSING', 'IN_PROGRESS']:
                    print("🔄 Erasure IN PROGRESS")
                elif status.upper() == 'FAILED':
                    print("❌ Erasure FAILED")
                else:
                    print(f"❓ Status: {status}")
            
            # Check for completion time if available
            if 'completed_at' in data:
                print(f"📅 Completed at: {data['completed_at']}")
            
            # Check for any error messages
            if 'error_message' in data:
                print(f"⚠️ Error: {data['error_message']}")
                    
            # Return the data directly, not the wrapped result
            return {"success": True, "data": data}
            
        elif response.status_code == 404:
            print(f"❌ Request ID not found")
            print(f"Response: {response.text}")
            return {"error": "Request ID not found"}
            
        else:
            print(f"❌ Error retrieving status")
            print(f"Response: {response.text}")
            return {"error": response.text}
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error making request: {str(e)}")
        return {"error": str(e)}

def main():
    """Main function to check all request statuses"""
    
    print("="*60)
    print("🔍 SEON Erase API - Status Check")
    print(f"📅 Check Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print("="*60)
    
    results = []
    
    # Check status for each request ID
    for request_info in REQUEST_IDS:
        result = check_request_status(
            request_info['id'],
            f"{request_info['description']} (Submitted: {request_info['submitted']})"
        )
        
        results.append({
            "request_id": request_info['id'],
            "description": request_info['description'],
            "result": result
        })
        
        # Small delay between requests
        time.sleep(1)
    
    # Summary
    print("\n" + "="*60)
    print("📊 SUMMARY")
    print("="*60)
    
    for i, result in enumerate(results, 1):
        print(f"\n{i}. {result['description']}")
        print(f"   Request ID: {result['request_id']}")
        
        if 'error' in result['result']:
            print(f"   Status: ❌ Error - {result['result']['error']}")
        else:
            # Check if data is nested or direct
            if 'data' in result['result']:
                data = result['result']['data']
            else:
                data = result['result']
                
            if 'status' in data:
                status = data['status']
                if status.upper() == 'COMPLETED':
                    print(f"   Status: ✅ {status}")
                elif status.upper() in ['PENDING', 'PROCESSING', 'IN_PROGRESS']:
                    print(f"   Status: ⏳ {status}")
                elif status.upper() == 'FAILED':
                    print(f"   Status: ❌ {status}")
                else:
                    print(f"   Status: ❓ {status}")
            else:
                print(f"   Status: Retrieved successfully")
    
    print("\n" + "="*60)
    print("⚠️ Note: Erasure process can take up to 2 days to complete")
    print("="*60)

if __name__ == "__main__":
    main()