"""
Unit tests that don't require internet access.
These tests verify the framework is set up correctly.
"""

import pytest
from config import Config


class TestFrameworkSetup:
    """Tests to verify the testing framework is properly configured"""
    
    @pytest.mark.smoke
    def test_config_exists(self):
        """Test that config module is properly imported"""
        assert Config is not None
    
    @pytest.mark.smoke
    def test_base_url_configured(self):
        """Test that BASE_URL is configured"""
        assert hasattr(Config, 'BASE_URL')
        assert isinstance(Config.BASE_URL, str)
        assert len(Config.BASE_URL) > 0
    
    @pytest.mark.smoke
    def test_timeout_configured(self):
        """Test that REQUEST_TIMEOUT is configured"""
        assert hasattr(Config, 'REQUEST_TIMEOUT')
        assert isinstance(Config.REQUEST_TIMEOUT, int)
        assert Config.REQUEST_TIMEOUT > 0
    
    @pytest.mark.smoke
    def test_headers_configured(self):
        """Test that DEFAULT_HEADERS is configured"""
        assert hasattr(Config, 'DEFAULT_HEADERS')
        assert isinstance(Config.DEFAULT_HEADERS, dict)
        assert "Content-Type" in Config.DEFAULT_HEADERS
        assert "Accept" in Config.DEFAULT_HEADERS
    
    def test_pytest_markers(self):
        """Test that pytest markers are working"""
        # This test verifies pytest is running correctly
        assert True


class TestPytestFeatures:
    """Tests to verify pytest features are working including assertions, 
    string operations, list operations, and dictionary operations"""
    
    def test_assertions(self):
        """Test basic assertions"""
        assert 1 + 1 == 2
        assert "hello".upper() == "HELLO"
        assert [1, 2, 3] == [1, 2, 3]
    
    def test_string_operations(self):
        """Test string operations"""
        test_string = "API Testing"
        assert "API" in test_string
        assert test_string.lower() == "api testing"
        assert len(test_string) == 11
    
    def test_list_operations(self):
        """Test list operations"""
        test_list = [1, 2, 3, 4, 5]
        assert len(test_list) == 5
        assert 3 in test_list
        assert test_list[0] == 1
        assert test_list[-1] == 5
    
    def test_dict_operations(self):
        """Test dictionary operations"""
        test_dict = {"key1": "value1", "key2": "value2"}
        assert "key1" in test_dict
        assert test_dict["key1"] == "value1"
        assert len(test_dict) == 2
