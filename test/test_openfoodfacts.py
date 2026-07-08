from unittest.mock import patch, Mock
import sys
import os
import requests

# Add parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from openfoodfacts import OpenFoodFactsAPI

def test_fetch_product_by_barcode_success():
    with patch('requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'status': 1,
            'product': {
                'product_name': 'Test Product',
                'brands': 'Test Brand',
                'categories': 'Test Category',
                'generic_name': 'Test Description'
            }
        }
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_product_by_barcode('123456')
        assert result is not None
        assert result['name'] == 'Test Product'
        assert result['brand'] == 'Test Brand'

def test_fetch_product_by_barcode_not_found():
    with patch('requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'status': 0}
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_product_by_barcode('999999')
        assert result is None

def test_fetch_product_by_barcode_error():
    with patch('requests.get') as mock_get:
        # Use requests.RequestException
        mock_get.side_effect = requests.RequestException("Network error")
        result = OpenFoodFactsAPI.fetch_product_by_barcode('123456')
        assert result is None

def test_fetch_product_by_name_success():
    with patch('requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'products': [{
                'product_name': 'Test Product',
                'code': '123456',
                'brands': 'Test Brand'
            }]
        }
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_product_by_name('test')
        assert result is not None
        assert result['name'] == 'Test Product'

def test_fetch_product_by_name_not_found():
    with patch('requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'products': []}
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_product_by_name('nonexistent')
        assert result is None

def test_fetch_product_by_name_error():
    with patch('requests.get') as mock_get:
        mock_get.side_effect = requests.RequestException("Network error")
        result = OpenFoodFactsAPI.fetch_product_by_name('test')
        assert result is None