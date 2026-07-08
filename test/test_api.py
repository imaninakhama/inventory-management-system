import pytest
import sys
import os

# Add the parent directory to the path so we can import app
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['INVENTORY'] = []
    app.config['ID_COUNTER'] = 1
    with app.test_client() as client:
        yield client

def test_get_all_items_empty(client):
    response = client.get('/inventory')
    assert response.status_code == 200
    assert response.json == []

def test_add_item(client):
    item_data = {
        'name': 'Test Product',
        'barcode': '123456789',
        'price': 19.99,
        'stock': 10,
        'description': 'Test description',
        'brand': 'Test Brand',
        'category': 'Test Category'
    }
    response = client.post('/inventory', json=item_data)
    assert response.status_code == 201
    data = response.json
    assert data['name'] == item_data['name']
    assert data['barcode'] == item_data['barcode']
    assert data['id'] == 1

def test_get_item_by_id(client):
    item_data = {'name': 'Test', 'barcode': '123', 'price': 9.99, 'stock': 5}
    client.post('/inventory', json=item_data)
    
    response = client.get('/inventory/1')
    assert response.status_code == 200
    assert response.json['name'] == 'Test'
    assert response.json['id'] == 1

def test_get_item_not_found(client):
    response = client.get('/inventory/999')
    assert response.status_code == 404
    assert response.json['error'] == 'Item not found'

def test_update_item(client):
    item_data = {'name': 'Original', 'barcode': '123', 'price': 9.99, 'stock': 5}
    client.post('/inventory', json=item_data)
    
    update_data = {'name': 'Updated', 'price': 19.99}
    response = client.patch('/inventory/1', json=update_data)
    assert response.status_code == 200
    assert response.json['name'] == 'Updated'
    assert response.json['price'] == 19.99

def test_delete_item(client):
    item_data = {'name': 'To Delete', 'barcode': '123', 'price': 9.99, 'stock': 5}
    client.post('/inventory', json=item_data)
    
    response = client.delete('/inventory/1')
    assert response.status_code == 200
    assert response.json['message'] == 'Item deleted successfully'
    
    response = client.get('/inventory/1')
    assert response.status_code == 404

def test_add_item_duplicate_barcode(client):
    item_data = {'name': 'Product 1', 'barcode': '123456', 'price': 9.99, 'stock': 5}
    client.post('/inventory', json=item_data)
    
    item_data2 = {'name': 'Product 2', 'barcode': '123456', 'price': 14.99, 'stock': 3}
    response = client.post('/inventory', json=item_data2)
    assert response.status_code == 409
    assert response.json['error'] == 'Item with this barcode already exists'