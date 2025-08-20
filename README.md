# SEON Erase API Client

A Python client for SEON's GDPR-compliant data erasure API, enabling automated deletion of user data for privacy compliance.

## 🚀 Features

- **GDPR Compliance**: Implement Article 17 (Right to Erasure) requirements
- **Multiple Deletion Methods**: Delete by email, user ID, or transaction ID
- **Date Range Support**: Target specific time periods (up to 7 days)
- **Status Tracking**: Monitor erasure request progress
- **Batch Processing**: Handle multiple deletion requests efficiently
- **Comprehensive Error Handling**: Robust retry logic and error management

## 📋 Prerequisites

- Python 3.7+
- SEON API key with erasure permissions
- Configured domain identifier in SEON (e.g., "FRAUD")

## 🛠️ Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/seon-erase-api.git
cd seon-erase-api
```

2. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your SEON credentials
```

## ⚙️ Configuration

Edit `.env` file with your credentials:

```env
SEON_API_KEY=your-api-key-here
SEON_DOMAIN=FRAUD  # Your domain identifier in SEON
SEON_BASE_URL=https://api.seon.io

# Optional test configuration
TEST_EMAIL_1=test1@example.com
TEST_EMAIL_2=test2@example.com
```

## 📖 Usage

### Basic Erasure Request

```python
from seon_erase_test import SEONEraseAPI

# Initialize client
client = SEONEraseAPI(
    base_url="https://api.seon.io",
    api_key="your-api-key"
)

# Delete by emails
result = client.delete_by_emails(
    domains=["FRAUD"],
    emails=["user@example.com"]
)

print(f"Request ID: {result.get('request_id')}")
```

### Check Erasure Status

```python
from check_erase_status import check_request_status

# Check status of erasure request
status = check_request_status(
    request_id="your-request-id",
    description="User deletion request"
)
```

### Running Test Scripts

1. **Test erasure functionality**:
```bash
python seon_erase_test.py
```

2. **Check request status**:
```bash
python check_erase_status.py
```

3. **Test domain configurations**:
```bash
python test_domain_variations.py
```

## 📁 Project Structure

```
seon-erase-api/
├── seon_erase_test.py          # Main erasure client
├── check_erase_status.py        # Status monitoring
├── test_simple_erase.py         # Simple test scenarios
├── test_domain_variations.py    # Domain configuration tests
├── IMPLEMENTATION_GUIDE.md      # Detailed implementation guide
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
└── README.md                    # This file
```

## 📚 Documentation

### Available Methods

#### `delete_by_emails(domains, emails, start_date=None, end_date=None)`
Delete user data by email addresses.

#### `delete_by_transaction_ids(domains, transaction_ids)`
Delete data associated with specific transaction IDs.

#### `delete_by_user_ids(domains, user_ids)`
Delete data for specific user IDs.

#### `check_request_status(request_id)`
Check the status of an erasure request.

### Status Values

- `PENDING`: Request received but not started
- `IN_PROGRESS`: Currently processing
- `COMPLETED`: Successfully completed
- `FAILED`: Processing failed

## 🔍 Testing

Run the test suite:

```bash
# Basic functionality test
python test_simple_erase.py

# Domain configuration test
python test_domain_variations.py

# Full integration test
python seon_erase_test.py
```

## 🚨 Important Notes

- **Processing Time**: Erasure requests can take up to 48 hours to complete
- **No Cancellation**: Once submitted, erasure requests cannot be cancelled
- **Domain Configuration**: Ensure your domain identifier is correctly configured in SEON
- **Rate Limiting**: Implement appropriate delays between batch requests

## 📝 GDPR Compliance

This tool supports GDPR Article 17 (Right to Erasure) by:
- Providing verifiable erasure requests via unique request IDs
- Processing requests within 48 hours ("without undue delay")
- Supporting selective erasure by date range
- Maintaining audit trails for compliance

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For issues or questions:
- Check the [Implementation Guide](IMPLEMENTATION_GUIDE.md) for detailed documentation
- Open an issue on GitHub
- Contact SEON support for API-specific questions

## 🔒 Security

- Never commit API keys or sensitive data
- Always use environment variables for credentials
- Review `.gitignore` before committing
- Use secure storage for request IDs in production

## 📊 Status Codes

| Code | Description | Action |
|------|-------------|--------|
| 201 | Created | Request accepted |
| 400 | Bad Request | Check domain/payload |
| 401 | Unauthorized | Verify API key |
| 404 | Not Found | Check request ID |
| 429 | Rate Limited | Implement delays |

## 🏷️ Version

- **Version**: 1.0.0
- **API Version**: SEON Erase API v2
- **Last Updated**: August 2025

---

**Note**: This tool is for legitimate GDPR compliance purposes only. Ensure you have proper authorization before deleting user data.