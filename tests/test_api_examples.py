"""
Sample API tests using JSONPlaceholder as a test API.
This demonstrates basic API testing patterns.
"""

import pytest
import requests
from config import Config


class TestAPIBasics:
    """Basic API test examples"""
    
    @pytest.mark.api
    @pytest.mark.smoke
    def test_get_all_posts(self):
        """Test GET request to retrieve all posts"""
        url = f"{Config.BASE_URL}/posts"
        response = requests.get(url, timeout=Config.REQUEST_TIMEOUT)
        
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0
    
    @pytest.mark.api
    def test_get_single_post(self):
        """Test GET request to retrieve a single post"""
        post_id = 1
        url = f"{Config.BASE_URL}/posts/{post_id}"
        response = requests.get(url, timeout=Config.REQUEST_TIMEOUT)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == post_id
        assert "title" in data
        assert "body" in data
        assert "userId" in data
    
    @pytest.mark.api
    def test_create_post(self):
        """Test POST request to create a new post"""
        url = f"{Config.BASE_URL}/posts"
        payload = {
            "title": "Test Post",
            "body": "This is a test post body",
            "userId": 1
        }
        
        response = requests.post(
            url, 
            json=payload, 
            headers=Config.DEFAULT_HEADERS,
            timeout=Config.REQUEST_TIMEOUT
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]
    
    @pytest.mark.api
    def test_update_post(self):
        """Test PUT request to update a post"""
        post_id = 1
        url = f"{Config.BASE_URL}/posts/{post_id}"
        payload = {
            "id": post_id,
            "title": "Updated Title",
            "body": "Updated body content",
            "userId": 1
        }
        
        response = requests.put(
            url,
            json=payload,
            headers=Config.DEFAULT_HEADERS,
            timeout=Config.REQUEST_TIMEOUT
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
    
    @pytest.mark.api
    def test_delete_post(self):
        """Test DELETE request to remove a post"""
        post_id = 1
        url = f"{Config.BASE_URL}/posts/{post_id}"
        
        response = requests.delete(url, timeout=Config.REQUEST_TIMEOUT)
        
        assert response.status_code == 200
    
    @pytest.mark.api
    def test_invalid_endpoint(self):
        """Test handling of invalid endpoint"""
        url = f"{Config.BASE_URL}/invalid-endpoint"
        response = requests.get(url, timeout=Config.REQUEST_TIMEOUT)
        
        assert response.status_code == 404
