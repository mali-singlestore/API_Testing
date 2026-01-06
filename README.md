# API Testing Framework

A Python-based API testing framework using pytest and requests. This framework provides a structured approach to testing RESTful APIs with example tests included.

## Features

- **pytest framework**: Industry-standard testing framework
- **requests library**: Simple and elegant HTTP library
- **Organized structure**: Clear separation of tests and configuration
- **Example tests**: Demonstrates GET, POST, PUT, DELETE operations
- **Configurable**: Easy to configure base URLs and settings
- **Markers**: Test categorization with pytest markers (smoke, api)

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/mali-singlestore/API_Testing.git
cd API_Testing
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
API_Testing/
├── config.py              # Configuration settings for API tests
├── requirements.txt       # Python dependencies
├── pytest.ini            # Pytest configuration
├── tests/                # Test directory
│   ├── __init__.py
│   ├── test_api_examples.py  # Sample API tests
│   └── test_framework.py     # Framework validation tests
└── README.md             # This file
```

## Configuration

Edit `config.py` to configure your API testing settings:

- `BASE_URL`: The base URL of the API you want to test
- `REQUEST_TIMEOUT`: Timeout for API requests
- `DEFAULT_HEADERS`: Default headers for API requests

## Running Tests

### Run all tests:
```bash
pytest
```

### Run tests with verbose output:
```bash
pytest -v
```

### Run specific test file:
```bash
pytest tests/test_api_examples.py
```

### Run tests by marker:
```bash
# Run only smoke tests
pytest -m smoke

# Run only API tests
pytest -m api
```

### Generate HTML report:
```bash
pytest --html=report.html --self-contained-html
```

## Example Tests

The framework includes two test files:

### test_framework.py
Framework validation tests that verify the testing setup is working correctly. These tests don't require internet access:
- **test_config_exists**: Validates config module import
- **test_base_url_configured**: Checks BASE_URL configuration
- **test_timeout_configured**: Validates timeout settings
- **test_headers_configured**: Checks default headers
- **test_assertions**: Demonstrates basic pytest assertions
- And more...

### test_api_examples.py
Example tests using JSONPlaceholder (a free fake REST API). **Note: These tests require internet access**:
- **test_get_all_posts**: Tests GET request to retrieve all posts
- **test_get_single_post**: Tests GET request for a single resource
- **test_create_post**: Tests POST request to create a resource
- **test_update_post**: Tests PUT request to update a resource
- **test_delete_post**: Tests DELETE request to remove a resource
- **test_invalid_endpoint**: Tests error handling for invalid endpoints

## Writing Your Own Tests

1. Create a new test file in the `tests/` directory (must start with `test_`)
2. Import required modules:
```python
import pytest
import requests
from config import Config
```

3. Write test functions (must start with `test_`):
```python
@pytest.mark.api
def test_your_api_endpoint():
    url = f"{Config.BASE_URL}/your-endpoint"
    response = requests.get(url)
    assert response.status_code == 200
```

## Best Practices

- Use descriptive test names that explain what is being tested
- Add appropriate pytest markers to categorize tests
- Use assertions to validate response status codes, headers, and body
- Keep tests independent and isolated
- Use the Config class for environment-specific settings
- Clean up test data when necessary

## Contributing

Feel free to contribute by:
- Adding new test examples
- Improving documentation
- Suggesting new features
- Reporting bugs

## License

This project is available for educational and testing purposes.