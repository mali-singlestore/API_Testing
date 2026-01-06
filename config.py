"""
Configuration file for API tests.
"""

class Config:
    """API Test Configuration"""
    
    # Base URL for the API being tested
    BASE_URL = "https://jsonplaceholder.typicode.com"
    
    # Timeout for API requests (seconds)
    REQUEST_TIMEOUT = 30
    
    # Default headers
    DEFAULT_HEADERS = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
