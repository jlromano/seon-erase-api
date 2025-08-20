# SEON Erase API Implementation Guide

## Table of Contents
1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Deletion Request Implementation](#deletion-request-implementation)
4. [Status Check Implementation](#status-check-implementation)
5. [Complete Python Implementation](#complete-python-implementation)
6. [Integration Examples](#integration-examples)
7. [Error Handling](#error-handling)
8. [Best Practices](#best-practices)
9. [Compliance Considerations](#compliance-considerations)

---

## Overview

The SEON Erase API enables GDPR-compliant data deletion for user information processed through SEON's fraud prevention services. This guide covers implementation for both submitting erasure requests and monitoring their status.

### Key Features
- Submit data erasure requests by email, user ID, or transaction ID
- Optional date range filtering (maximum 7 days)
- Track erasure progress via request IDs
- Processing time up to 48 hours

---

## Prerequisites

### Required Information
- **API Key**: Your SEON API key with erasure permissions
- **Domain Identifier**: `FRAUD` (for VerifyMyAge integration)
- **Base URL**: `https://api.seon.io`

### Dependencies
```bash
pip install requests
```

### Authentication
All requests require the `X-API-KEY` header:
```python
headers = {
    "Content-Type": "application/json",
    "X-API-KEY": "your-api-key-here"
}
```

---

## Deletion Request Implementation

### Endpoint
```
POST https://api.seon.io/SeonRestService/erase-api/v2
```

### Request Formats

#### 1. Delete by Email (All Historical Data)
```python
import requests
import json

def delete_user_data_by_email(emails):
    """
    Submit erasure request for specific email addresses
    
    Args:
        emails: List of email addresses to erase
    
    Returns:
        dict: Response containing request_id for tracking
    """
    url = "https://api.seon.io/SeonRestService/erase-api/v2"
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": "your-api-key-here"
    }
    
    payload = {
        "domains": ["FRAUD"],  # Use your specific domain identifier
        "emails": emails
    }
    
    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 201:
        result = response.json()
        request_id = result['data']['request_id']
        print(f"✅ Erasure request submitted. ID: {request_id}")
        return result
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
        return None

# Example usage
emails_to_delete = ["user1@example.com", "user2@example.com"]
result = delete_user_data_by_email(emails_to_delete)
```

#### 2. Delete by Email with Date Range
```python
from datetime import datetime, timedelta

def delete_user_data_with_date_range(emails, days_back=7):
    """
    Submit erasure request for emails within a specific date range
    
    Args:
        emails: List of email addresses
        days_back: Number of days to go back (max 7)
    
    Returns:
        dict: Response containing request_id
    """
    url = "https://api.seon.io/SeonRestService/erase-api/v2"
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": "your-api-key-here"
    }
    
    # Calculate date range
    end_date = datetime.now()
    start_date = end_date - timedelta(days=min(days_back, 7))
    
    payload = {
        "domains": ["FRAUD"],
        "emails": emails,
        "start": start_date.strftime("%Y-%m-%dT%H:%M:%S"),
        "end": end_date.strftime("%Y-%m-%dT%H:%M:%S")
    }
    
    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 201:
        result = response.json()
        request_id = result['data']['request_id']
        print(f"✅ Erasure request submitted for {days_back} days. ID: {request_id}")
        return result
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
        return None

# Example usage
result = delete_user_data_with_date_range(["user@example.com"], days_back=7)
```

#### 3. Delete by Transaction IDs
```python
def delete_by_transaction_ids(transaction_ids):
    """
    Submit erasure request for specific transaction IDs
    
    Args:
        transaction_ids: List of transaction IDs to erase
    
    Returns:
        dict: Response containing request_id
    """
    url = "https://api.seon.io/SeonRestService/erase-api/v2"
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": "your-api-key-here"
    }
    
    payload = {
        "domains": ["FRAUD"],
        "transaction_ids": transaction_ids
    }
    
    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 201:
        result = response.json()
        request_id = result['data']['request_id']
        print(f"✅ Erasure request submitted for transactions. ID: {request_id}")
        return result
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
        return None

# Example usage
txn_ids = ["txn_123456", "txn_789012"]
result = delete_by_transaction_ids(txn_ids)
```

#### 4. Delete by User IDs
```python
def delete_by_user_ids(user_ids):
    """
    Submit erasure request for specific user IDs
    
    Args:
        user_ids: List of user IDs to erase
    
    Returns:
        dict: Response containing request_id
    """
    url = "https://api.seon.io/SeonRestService/erase-api/v2"
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": "your-api-key-here"
    }
    
    payload = {
        "domains": ["FRAUD"],
        "user_ids": user_ids
    }
    
    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 201:
        result = response.json()
        request_id = result['data']['request_id']
        print(f"✅ Erasure request submitted for users. ID: {request_id}")
        return result
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
        return None

# Example usage
user_ids = ["user_abc123", "user_def456"]
result = delete_by_user_ids(user_ids)
```

### Success Response Format
```json
{
    "success": true,
    "data": {
        "request_id": "8e0a2609-5a87-447b-9f87-5c778797490d"
    },
    "error": {}
}
```

---

## Status Check Implementation

### Endpoint
```
GET https://api.seon.io/SeonRestService/erase-api/v2/{request_id}
```

### Basic Status Check
```python
def check_erasure_status(request_id):
    """
    Check the status of an erasure request
    
    Args:
        request_id: The request ID from the deletion request
    
    Returns:
        dict: Status information
    """
    url = f"https://api.seon.io/SeonRestService/erase-api/v2/{request_id}"
    
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": "your-api-key-here"
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        status = result.get('status', 'UNKNOWN')
        
        print(f"Request ID: {request_id}")
        print(f"Status: {status}")
        
        if status == 'COMPLETED':
            print("✅ Erasure completed successfully")
        elif status == 'IN_PROGRESS':
            print("🔄 Erasure in progress")
        elif status == 'PENDING':
            print("⏳ Erasure pending")
        elif status == 'FAILED':
            print("❌ Erasure failed")
            
        return result
    else:
        print(f"❌ Error checking status: {response.status_code}")
        return None

# Example usage
status = check_erasure_status("8e0a2609-5a87-447b-9f87-5c778797490d")
```

### Batch Status Check
```python
def check_multiple_statuses(request_ids):
    """
    Check status of multiple erasure requests
    
    Args:
        request_ids: List of request IDs to check
    
    Returns:
        dict: Status information for each request
    """
    results = {}
    
    for request_id in request_ids:
        print(f"\nChecking {request_id}...")
        status = check_erasure_status(request_id)
        results[request_id] = status
        time.sleep(0.5)  # Rate limiting
    
    return results

# Example usage
request_ids = [
    "8e0a2609-5a87-447b-9f87-5c778797490d",
    "ca3d6c99-bfa6-4a3c-b567-ebd1ef418a15"
]
statuses = check_multiple_statuses(request_ids)
```

### Status Response Format
```json
{
    "request_id": "8e0a2609-5a87-447b-9f87-5c778797490d",
    "status": "IN_PROGRESS"
}
```

### Status Values
- `PENDING`: Request received but not started
- `IN_PROGRESS`: Currently processing
- `COMPLETED`: Successfully completed
- `FAILED`: Processing failed

---

## Complete Python Implementation

### Full Client Class
```python
import requests
import json
from datetime import datetime, timedelta
import time
from typing import List, Dict, Optional

class SEONEraseClient:
    """
    Client for SEON Erase API operations
    """
    
    def __init__(self, api_key: str, domain: str = "FRAUD"):
        """
        Initialize SEON Erase API client
        
        Args:
            api_key: Your SEON API key
            domain: Domain identifier (default: FRAUD)
        """
        self.api_key = api_key
        self.domain = domain
        self.base_url = "https://api.seon.io/SeonRestService/erase-api/v2"
        self.headers = {
            "Content-Type": "application/json",
            "X-API-KEY": self.api_key
        }
    
    def delete_by_emails(self, 
                        emails: List[str], 
                        start_date: Optional[datetime] = None,
                        end_date: Optional[datetime] = None) -> Optional[str]:
        """
        Submit erasure request for email addresses
        
        Args:
            emails: List of email addresses
            start_date: Optional start date for range
            end_date: Optional end date for range
            
        Returns:
            Request ID if successful, None otherwise
        """
        payload = {
            "domains": [self.domain],
            "emails": emails
        }
        
        # Add date range if provided
        if start_date and end_date:
            if (end_date - start_date).days > 7:
                raise ValueError("Date range cannot exceed 7 days")
            
            payload["start"] = start_date.strftime("%Y-%m-%dT%H:%M:%S")
            payload["end"] = end_date.strftime("%Y-%m-%dT%H:%M:%S")
        
        try:
            response = requests.post(
                self.base_url,
                json=payload,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 201:
                result = response.json()
                request_id = result['data']['request_id']
                print(f"✅ Erasure request submitted: {request_id}")
                return request_id
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                return None
                
        except requests.RequestException as e:
            print(f"❌ Request failed: {e}")
            return None
    
    def delete_by_transaction_ids(self, transaction_ids: List[str]) -> Optional[str]:
        """
        Submit erasure request for transaction IDs
        
        Args:
            transaction_ids: List of transaction IDs
            
        Returns:
            Request ID if successful, None otherwise
        """
        payload = {
            "domains": [self.domain],
            "transaction_ids": transaction_ids
        }
        
        try:
            response = requests.post(
                self.base_url,
                json=payload,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 201:
                result = response.json()
                request_id = result['data']['request_id']
                print(f"✅ Erasure request submitted: {request_id}")
                return request_id
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                return None
                
        except requests.RequestException as e:
            print(f"❌ Request failed: {e}")
            return None
    
    def delete_by_user_ids(self, user_ids: List[str]) -> Optional[str]:
        """
        Submit erasure request for user IDs
        
        Args:
            user_ids: List of user IDs
            
        Returns:
            Request ID if successful, None otherwise
        """
        payload = {
            "domains": [self.domain],
            "user_ids": user_ids
        }
        
        try:
            response = requests.post(
                self.base_url,
                json=payload,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 201:
                result = response.json()
                request_id = result['data']['request_id']
                print(f"✅ Erasure request submitted: {request_id}")
                return request_id
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                return None
                
        except requests.RequestException as e:
            print(f"❌ Request failed: {e}")
            return None
    
    def check_status(self, request_id: str) -> Optional[Dict]:
        """
        Check status of an erasure request
        
        Args:
            request_id: The request ID to check
            
        Returns:
            Status information dict if successful, None otherwise
        """
        url = f"{self.base_url}/{request_id}"
        
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                status = result.get('status', 'UNKNOWN')
                
                # Print status with appropriate emoji
                status_emoji = {
                    'COMPLETED': '✅',
                    'IN_PROGRESS': '🔄',
                    'PENDING': '⏳',
                    'FAILED': '❌'
                }.get(status, '❓')
                
                print(f"{status_emoji} Status: {status} for request {request_id}")
                return result
            else:
                print(f"❌ Error checking status: {response.status_code}")
                return None
                
        except requests.RequestException as e:
            print(f"❌ Request failed: {e}")
            return None
    
    def wait_for_completion(self, 
                           request_id: str, 
                           max_wait_hours: int = 48,
                           check_interval_minutes: int = 30) -> bool:
        """
        Wait for an erasure request to complete
        
        Args:
            request_id: The request ID to monitor
            max_wait_hours: Maximum hours to wait (default: 48)
            check_interval_minutes: Minutes between checks (default: 30)
            
        Returns:
            True if completed successfully, False otherwise
        """
        max_checks = (max_wait_hours * 60) // check_interval_minutes
        check_count = 0
        
        print(f"⏳ Monitoring request {request_id}...")
        print(f"Will check every {check_interval_minutes} minutes for up to {max_wait_hours} hours")
        
        while check_count < max_checks:
            status_info = self.check_status(request_id)
            
            if not status_info:
                return False
            
            status = status_info.get('status', 'UNKNOWN')
            
            if status == 'COMPLETED':
                print(f"✅ Erasure completed successfully!")
                return True
            elif status == 'FAILED':
                print(f"❌ Erasure failed!")
                return False
            
            check_count += 1
            if check_count < max_checks:
                print(f"Waiting {check_interval_minutes} minutes before next check...")
                time.sleep(check_interval_minutes * 60)
        
        print(f"⚠️ Timeout: Erasure not completed after {max_wait_hours} hours")
        return False

# Example usage
if __name__ == "__main__":
    # Initialize client
    client = SEONEraseClient(api_key="your-api-key-here", domain="FRAUD")
    
    # Submit erasure request
    emails = ["user@example.com"]
    request_id = client.delete_by_emails(emails)
    
    if request_id:
        # Check status immediately
        client.check_status(request_id)
        
        # Optional: Wait for completion
        # completed = client.wait_for_completion(request_id, check_interval_minutes=5)
```

---

## Integration Examples

### Django Integration
```python
# views.py
from django.http import JsonResponse
from django.views import View
from .seon_client import SEONEraseClient
import os

class GDPREraseView(View):
    def post(self, request):
        """Handle GDPR erasure request"""
        email = request.POST.get('email')
        
        if not email:
            return JsonResponse({'error': 'Email required'}, status=400)
        
        client = SEONEraseClient(
            api_key=os.environ.get('SEON_API_KEY'),
            domain="FRAUD"
        )
        
        request_id = client.delete_by_emails([email])
        
        if request_id:
            # Store request_id for tracking
            # GDPRRequest.objects.create(email=email, request_id=request_id)
            
            return JsonResponse({
                'success': True,
                'request_id': request_id,
                'message': 'Erasure request submitted successfully'
            })
        else:
            return JsonResponse({
                'error': 'Failed to submit erasure request'
            }, status=500)

class GDPRStatusView(View):
    def get(self, request, request_id):
        """Check GDPR erasure status"""
        client = SEONEraseClient(
            api_key=os.environ.get('SEON_API_KEY'),
            domain="FRAUD"
        )
        
        status = client.check_status(request_id)
        
        if status:
            return JsonResponse(status)
        else:
            return JsonResponse({
                'error': 'Failed to check status'
            }, status=500)
```

### Flask Integration
```python
# app.py
from flask import Flask, request, jsonify
from seon_client import SEONEraseClient
import os

app = Flask(__name__)

@app.route('/gdpr/erase', methods=['POST'])
def gdpr_erase():
    """Handle GDPR erasure request"""
    data = request.get_json()
    email = data.get('email')
    
    if not email:
        return jsonify({'error': 'Email required'}), 400
    
    client = SEONEraseClient(
        api_key=os.environ.get('SEON_API_KEY'),
        domain="FRAUD"
    )
    
    request_id = client.delete_by_emails([email])
    
    if request_id:
        return jsonify({
            'success': True,
            'request_id': request_id,
            'message': 'Erasure request submitted successfully'
        })
    else:
        return jsonify({'error': 'Failed to submit erasure request'}), 500

@app.route('/gdpr/status/<request_id>', methods=['GET'])
def gdpr_status(request_id):
    """Check GDPR erasure status"""
    client = SEONEraseClient(
        api_key=os.environ.get('SEON_API_KEY'),
        domain="FRAUD"
    )
    
    status = client.check_status(request_id)
    
    if status:
        return jsonify(status)
    else:
        return jsonify({'error': 'Failed to check status'}), 500

if __name__ == '__main__':
    app.run(debug=True)
```

### Automated Batch Processing
```python
import csv
from datetime import datetime
from seon_client import SEONEraseClient

def process_gdpr_requests(csv_file):
    """
    Process GDPR erasure requests from CSV file
    
    CSV format:
    email,requested_date
    user1@example.com,2025-08-20
    user2@example.com,2025-08-20
    """
    client = SEONEraseClient(
        api_key="your-api-key-here",
        domain="FRAUD"
    )
    
    results = []
    
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        
        # Group emails for batch processing
        emails_batch = []
        
        for row in reader:
            emails_batch.append(row['email'])
            
            # Process in batches of 100
            if len(emails_batch) >= 100:
                request_id = client.delete_by_emails(emails_batch)
                results.append({
                    'batch_size': len(emails_batch),
                    'request_id': request_id,
                    'timestamp': datetime.now().isoformat()
                })
                emails_batch = []
        
        # Process remaining emails
        if emails_batch:
            request_id = client.delete_by_emails(emails_batch)
            results.append({
                'batch_size': len(emails_batch),
                'request_id': request_id,
                'timestamp': datetime.now().isoformat()
            })
    
    # Save results
    with open('gdpr_requests.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    return results

# Example usage
results = process_gdpr_requests('gdpr_requests.csv')
print(f"Processed {len(results)} batches")
```

---

## Error Handling

### Common Error Codes

| Status Code | Error Code | Description | Solution |
|------------|------------|-------------|----------|
| 400 | GE100 | Bad Request Exception | Check domain configuration |
| 400 | RV103 | Invalid request body | Ensure domains array is not empty |
| 401 | 1004 | Invalid license key | Verify API key is correct |
| 404 | - | Request ID not found | Check if request ID exists |
| 429 | - | Rate limit exceeded | Implement rate limiting |
| 500 | - | Internal server error | Retry with exponential backoff |

### Robust Error Handling Example
```python
import time
from typing import Optional

def submit_erasure_with_retry(client: SEONEraseClient, 
                              emails: List[str],
                              max_retries: int = 3) -> Optional[str]:
    """
    Submit erasure request with retry logic
    
    Args:
        client: SEONEraseClient instance
        emails: List of emails to erase
        max_retries: Maximum number of retries
        
    Returns:
        Request ID if successful, None otherwise
    """
    for attempt in range(max_retries):
        try:
            request_id = client.delete_by_emails(emails)
            
            if request_id:
                return request_id
            
            # If failed but not an exception, wait before retry
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
                
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
    
    print(f"Failed after {max_retries} attempts")
    return None

# Example usage
client = SEONEraseClient(api_key="your-api-key", domain="FRAUD")
request_id = submit_erasure_with_retry(client, ["user@example.com"])
```

---

## Best Practices

### 1. Request ID Management
```python
import sqlite3
from datetime import datetime

class RequestIDTracker:
    """Track GDPR erasure request IDs"""
    
    def __init__(self, db_path='gdpr_requests.db'):
        self.conn = sqlite3.connect(db_path)
        self.create_table()
    
    def create_table(self):
        """Create tracking table"""
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS erasure_requests (
                request_id TEXT PRIMARY KEY,
                email TEXT,
                submitted_at TIMESTAMP,
                status TEXT,
                last_checked TIMESTAMP,
                completed_at TIMESTAMP
            )
        ''')
        self.conn.commit()
    
    def add_request(self, request_id: str, email: str):
        """Add new erasure request"""
        self.conn.execute('''
            INSERT INTO erasure_requests 
            (request_id, email, submitted_at, status, last_checked)
            VALUES (?, ?, ?, ?, ?)
        ''', (request_id, email, datetime.now(), 'PENDING', datetime.now()))
        self.conn.commit()
    
    def update_status(self, request_id: str, status: str):
        """Update request status"""
        query = '''
            UPDATE erasure_requests 
            SET status = ?, last_checked = ?
        '''
        params = [status, datetime.now()]
        
        if status == 'COMPLETED':
            query += ', completed_at = ?'
            params.append(datetime.now())
        
        query += ' WHERE request_id = ?'
        params.append(request_id)
        
        self.conn.execute(query, params)
        self.conn.commit()
    
    def get_pending_requests(self):
        """Get all pending requests"""
        cursor = self.conn.execute('''
            SELECT request_id, email, submitted_at 
            FROM erasure_requests 
            WHERE status IN ('PENDING', 'IN_PROGRESS')
        ''')
        return cursor.fetchall()

# Example usage
tracker = RequestIDTracker()
tracker.add_request('abc123', 'user@example.com')
tracker.update_status('abc123', 'IN_PROGRESS')
```

### 2. Logging and Audit Trail
```python
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename='gdpr_erasure.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_erasure_request(email: str, request_id: str):
    """Log erasure request for audit trail"""
    logging.info(f"GDPR_REQUEST|EMAIL:{email}|REQUEST_ID:{request_id}")

def log_erasure_completion(request_id: str, status: str):
    """Log erasure completion"""
    logging.info(f"GDPR_COMPLETE|REQUEST_ID:{request_id}|STATUS:{status}")

# Example usage
log_erasure_request('user@example.com', 'abc123')
log_erasure_completion('abc123', 'COMPLETED')
```

### 3. Rate Limiting
```python
import time
from collections import deque
from datetime import datetime, timedelta

class RateLimiter:
    """Simple rate limiter for API calls"""
    
    def __init__(self, max_calls: int, time_window: int):
        """
        Args:
            max_calls: Maximum number of calls
            time_window: Time window in seconds
        """
        self.max_calls = max_calls
        self.time_window = time_window
        self.calls = deque()
    
    def can_make_request(self) -> bool:
        """Check if request can be made"""
        now = datetime.now()
        
        # Remove old calls outside time window
        while self.calls and self.calls[0] < now - timedelta(seconds=self.time_window):
            self.calls.popleft()
        
        # Check if under limit
        return len(self.calls) < self.max_calls
    
    def add_request(self):
        """Record a request"""
        self.calls.append(datetime.now())
    
    def wait_if_needed(self):
        """Wait if rate limit exceeded"""
        while not self.can_make_request():
            time.sleep(1)
        self.add_request()

# Example usage
rate_limiter = RateLimiter(max_calls=10, time_window=60)  # 10 calls per minute

def make_api_call():
    rate_limiter.wait_if_needed()
    # Make your API call here
    print("API call made")

# Make multiple calls
for i in range(15):
    make_api_call()
```

### 4. Monitoring Script
```python
#!/usr/bin/env python3
"""
Monitor GDPR erasure requests
Run as cron job: */30 * * * * python monitor_erasures.py
"""

import json
from datetime import datetime
from seon_client import SEONEraseClient
from request_tracker import RequestIDTracker

def monitor_pending_requests():
    """Check status of all pending erasure requests"""
    
    client = SEONEraseClient(
        api_key="your-api-key-here",
        domain="FRAUD"
    )
    
    tracker = RequestIDTracker()
    pending = tracker.get_pending_requests()
    
    print(f"[{datetime.now()}] Checking {len(pending)} pending requests...")
    
    for request_id, email, submitted_at in pending:
        status_info = client.check_status(request_id)
        
        if status_info:
            status = status_info.get('status', 'UNKNOWN')
            tracker.update_status(request_id, status)
            
            if status == 'COMPLETED':
                print(f"✅ Completed: {email} ({request_id})")
                # Send notification, update database, etc.
            elif status == 'FAILED':
                print(f"❌ Failed: {email} ({request_id})")
                # Handle failure, retry, notify, etc.
        
        time.sleep(1)  # Rate limiting

if __name__ == "__main__":
    monitor_pending_requests()
```

---

## Compliance Considerations

### GDPR Requirements

#### Article 17 - Right to Erasure
The SEON Erase API supports GDPR Article 17 compliance by:
- Providing verifiable erasure requests via request IDs
- Processing requests within 48 hours (meeting "without undue delay" requirement)
- Supporting selective erasure by date range
- Providing status tracking for audit trails

### Data Retention Policy
```python
def implement_retention_policy():
    """
    Example: Delete data older than retention period
    """
    from datetime import datetime, timedelta
    
    client = SEONEraseClient(api_key="your-api-key", domain="FRAUD")
    
    # Define retention period (e.g., 2 years)
    retention_days = 730
    cutoff_date = datetime.now() - timedelta(days=retention_days)
    
    # Get users to delete from your database
    # users_to_delete = get_users_older_than(cutoff_date)
    
    # Submit erasure requests
    # for batch in chunk_list(users_to_delete, 100):
    #     emails = [user.email for user in batch]
    #     request_id = client.delete_by_emails(emails)
    #     log_retention_deletion(request_id, emails)
```

### Audit Trail Requirements
```python
class GDPRAuditLog:
    """Maintain GDPR compliance audit log"""
    
    @staticmethod
    def log_request(user_email: str, request_type: str, details: dict):
        """Log GDPR request"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'user_email': user_email,
            'request_type': request_type,  # 'ERASURE', 'ACCESS', etc.
            'details': details,
            'ip_address': get_client_ip(),  # Implement based on framework
            'user_agent': get_user_agent()   # Implement based on framework
        }
        
        # Store in secure, immutable log
        # audit_logger.info(json.dumps(log_entry))
        
        return log_entry
```

### Response Time Tracking
```python
def track_erasure_metrics():
    """Track GDPR erasure performance metrics"""
    
    tracker = RequestIDTracker()
    completed = tracker.get_completed_requests_last_30_days()
    
    metrics = {
        'total_requests': len(completed),
        'average_completion_hours': 0,
        'max_completion_hours': 0,
        'compliance_rate': 0
    }
    
    completion_times = []
    for request in completed:
        submitted = request['submitted_at']
        completed = request['completed_at']
        hours = (completed - submitted).total_seconds() / 3600
        completion_times.append(hours)
    
    if completion_times:
        metrics['average_completion_hours'] = sum(completion_times) / len(completion_times)
        metrics['max_completion_hours'] = max(completion_times)
        # GDPR requires action "without undue delay" - typically interpreted as 30 days
        metrics['compliance_rate'] = sum(1 for t in completion_times if t <= 720) / len(completion_times) * 100
    
    return metrics
```

---

## Testing

### Unit Tests
```python
import unittest
from unittest.mock import Mock, patch
from seon_client import SEONEraseClient

class TestSEONEraseClient(unittest.TestCase):
    
    def setUp(self):
        self.client = SEONEraseClient(api_key="test-key", domain="FRAUD")
    
    @patch('requests.post')
    def test_delete_by_emails_success(self, mock_post):
        """Test successful email deletion"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {
            'success': True,
            'data': {'request_id': 'test-123'}
        }
        mock_post.return_value = mock_response
        
        request_id = self.client.delete_by_emails(['test@example.com'])
        
        self.assertEqual(request_id, 'test-123')
        mock_post.assert_called_once()
    
    @patch('requests.get')
    def test_check_status_in_progress(self, mock_get):
        """Test status check for in-progress request"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'request_id': 'test-123',
            'status': 'IN_PROGRESS'
        }
        mock_get.return_value = mock_response
        
        status = self.client.check_status('test-123')
        
        self.assertEqual(status['status'], 'IN_PROGRESS')
        mock_get.assert_called_once()

if __name__ == '__main__':
    unittest.main()
```

### Integration Tests
```python
def integration_test():
    """
    Full integration test (use in sandbox/test environment)
    """
    client = SEONEraseClient(
        api_key="sandbox-api-key",
        domain="FRAUD"
    )
    
    # Test email deletion
    test_email = f"test_{datetime.now().timestamp()}@example.com"
    request_id = client.delete_by_emails([test_email])
    
    assert request_id is not None, "Failed to submit erasure request"
    
    # Test status check
    status = client.check_status(request_id)
    assert status is not None, "Failed to check status"
    assert status['status'] in ['PENDING', 'IN_PROGRESS', 'COMPLETED'], "Invalid status"
    
    print("✅ Integration test passed")
    return True

# Run integration test
# integration_test()
```

---

## Troubleshooting

### Common Issues and Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| 400 Bad Request | Invalid domain | Use "FRAUD" or check with SEON support |
| 401 Unauthorised | Invalid API key | Verify API key is correct |
| Empty domains array error | Missing domain | Ensure domains array contains at least one value |
| Date range error | Range > 7 days | Limit date range to maximum 7 days |
| Request not found | Invalid request ID | Verify request ID was saved correctly |
| Timeout errors | Network issues | Implement retry logic with exponential backoff |

### Debug Mode
```python
import logging

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

# Add to client class
class SEONEraseClientDebug(SEONEraseClient):
    def _log_request(self, method, url, payload):
        """Log API request details"""
        logging.debug(f"API Request: {method} {url}")
        logging.debug(f"Headers: {self.headers}")
        logging.debug(f"Payload: {json.dumps(payload, indent=2)}")
    
    def _log_response(self, response):
        """Log API response details"""
        logging.debug(f"Response Status: {response.status_code}")
        logging.debug(f"Response Body: {response.text}")
```

---

## Appendix

### Environment Variables
```bash
# .env file
SEON_API_KEY=your-api-key-here
SEON_DOMAIN=FRAUD
SEON_BASE_URL=https://api.seon.io
```

### Configuration File
```yaml
# config.yaml
seon:
  api_key: ${SEON_API_KEY}
  domain: FRAUD
  base_url: https://api.seon.io
  
gdpr:
  max_wait_hours: 48
  check_interval_minutes: 30
  batch_size: 100
  retention_days: 730
  
logging:
  level: INFO
  file: gdpr_erasure.log
```

### Docker Implementation
```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY seon_client.py .
COPY monitor_erasures.py .

# Run monitoring script every 30 minutes
CMD ["python", "monitor_erasures.py"]
```

```yaml
# docker-compose.yml
version: '3.8'

services:
  gdpr-monitor:
    build: .
    environment:
      - SEON_API_KEY=${SEON_API_KEY}
      - SEON_DOMAIN=FRAUD
    volumes:
      - ./logs:/app/logs
      - ./data:/app/data
    restart: unless-stopped
```

---

*Documentation Generated: 20th August 2025*  
*Version: 1.0*  
*API Version: SEON Erase API v2*