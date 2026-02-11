
import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Ensure athena can be imported. Add project root to sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, PROJECT_ROOT)

from athena.memory.vectors import get_embedding

class TestADCFallback(unittest.TestCase):
    
    @patch('athena.memory.vectors.get_embedding_cache')
    @patch('athena.memory.vectors.os.getenv')
    @patch('google.auth.default')
    @patch('requests.post')
    def test_adc_usage_when_api_key_missing(self, mock_post, mock_auth_default, mock_getenv, mock_get_cache):
        # Bypass cache
        mock_cache = MagicMock()
        mock_cache.get.return_value = None
        mock_get_cache.return_value = mock_cache

        # 1. Simulate NO API Key
        # 1. Simulate NO API Key
        def side_effect(key):
            if key == "GOOGLE_API_KEY":
                return None
            return "some_other_var"
        mock_getenv.side_effect = side_effect
        
        # 2. Mock ADC Credentials
        mock_creds = MagicMock()
        mock_creds.token = "mock_adc_token"
        mock_auth_default.return_value = (mock_creds, "mock_project")
        
        # 3. Mock valid API response
        mock_response = MagicMock()
        mock_response.json.return_value = {"embedding": {"values": [0.1, 0.2, 0.3]}}
        mock_post.return_value = mock_response

        # 4. Call the function
        embedding = get_embedding("test text")
        
        # 5. Assertions
        # Verify ADC flow was triggered
        mock_auth_default.assert_called_once()
        mock_creds.refresh.assert_called_once()
        
        # Verify request used Bearer token instead of ?key=
        args, kwargs = mock_post.call_args
        url = args[0]
        headers = kwargs.get('headers', {})
        
        self.assertIn("Authorization", headers)
        self.assertEqual(headers["Authorization"], "Bearer mock_adc_token")
        self.assertNotIn("key=", url)
        self.assertEqual(embedding, [0.1, 0.2, 0.3])
        print("\n✅ Test Passed: ADC used when API Key missing")

    @patch('athena.memory.vectors.get_embedding_cache')
    @patch('athena.memory.vectors.os.getenv')
    def test_api_key_precedence(self, mock_getenv, mock_get_cache):
        # Bypass cache
        mock_cache = MagicMock()
        mock_cache.get.return_value = None
        mock_get_cache.return_value = mock_cache
        
        # 1. Simulate API Key PRESENT
        mock_getenv.return_value = "AIzaSy_MockKey"
        
        # Mock requests so we don't hit real API
        with patch('requests.post') as mock_post:
            mock_response = MagicMock()
            mock_response.json.return_value = {"embedding": {"values": [0.1, 0.2, 0.3]}}
            mock_post.return_value = mock_response
            
            # 2. Call function
            get_embedding("test text")
            
            # 3. Verify standard API key usage
            args, kwargs = mock_post.call_args
            url = args[0]
            
            self.assertIn("key=AIzaSy_MockKey", url)
            print("\n✅ Test Passed: API Key strictly used when present")

if __name__ == '__main__':
    unittest.main()
