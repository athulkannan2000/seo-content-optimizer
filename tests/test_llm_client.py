"""
Unit tests for OllamaClient
"""

import pytest
from unittest.mock import Mock, patch
from llm_client import OllamaClient


class TestOllamaClient:
    """Test suite for OllamaClient"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.client = OllamaClient(model='qwen2.5-coder:14b')
    
    def test_initialization(self):
        """Test client initialization"""
        assert self.client.model == 'qwen2.5-coder:14b'
        assert self.client.base_url == 'http://localhost:11434'
        assert self.client.generate_url == 'http://localhost:11434/api/generate'
    
    @patch('llm_client.requests.post')
    def test_generate_success(self, mock_post):
        """Test successful text generation"""
        mock_response = Mock()
        mock_response.json.return_value = {'response': 'Generated text'}
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        result = self.client.generate('Test prompt')
        
        assert result == 'Generated text'
        mock_post.assert_called_once()
    
    @patch('llm_client.requests.post')
    def test_generate_with_system_message(self, mock_post):
        """Test generation with system message"""
        mock_response = Mock()
        mock_response.json.return_value = {'response': 'Response'}
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        self.client.generate('Prompt', system='System message')
        
        call_args = mock_post.call_args
        assert call_args[1]['json']['system'] == 'System message'
    
    @patch('llm_client.requests.post')
    def test_generate_with_temperature(self, mock_post):
        """Test generation with custom temperature"""
        mock_response = Mock()
        mock_response.json.return_value = {'response': 'Response'}
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        self.client.generate('Prompt', temperature=0.9)
        
        call_args = mock_post.call_args
        assert call_args[1]['json']['temperature'] == 0.9
    
    @patch('llm_client.requests.post')
    def test_chat_success(self, mock_post):
        """Test successful chat completion"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'message': {'content': 'Chat response'}
        }
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        messages = [
            {'role': 'user', 'content': 'Hello'}
        ]
        result = self.client.chat(messages)
        
        assert result == 'Chat response'
    
    @patch('llm_client.requests.get')
    def test_check_model_availability_true(self, mock_get):
        """Test model availability check when model exists"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'models': [
                {'name': 'qwen2.5-coder:14b'},
                {'name': 'llama3.2:latest'}
            ]
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = self.client.check_model_availability()
        
        assert result is True
    
    @patch('llm_client.requests.get')
    def test_check_model_availability_false(self, mock_get):
        """Test model availability check when model doesn't exist"""
        mock_response = Mock()
        mock_response.json.return_value = {
            'models': [
                {'name': 'llama3.2:latest'}
            ]
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        result = self.client.check_model_availability()
        
        assert result is False


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
