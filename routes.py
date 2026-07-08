from flask import Blueprint, request, jsonify, current_app
from inventory import InventoryItem
from openfoodfacts import OpenFoodFactsAPI

inventory_bp = Blueprint('inventory', __name__)

@inventory_bp.route('/inventory', methods=['GET'])
def get_all_items():
    """Fetch all inventory items"""
    inventory = current_app.config['INVENTORY']
    return jsonify([item.to_dict() for item in inventory]), 200

@inventory_bp.route('/inventory/<int:id>', methods=['GET'])
def get_item(id):
    """Fetch a single item by ID"""
    inventory = current_app.config['INVENTORY']
    item = next((item for item in inventory if item.id == id), None)
    if item:
        return jsonify(item.to_dict()), 200
    return jsonify({'error': 'Item not found'}), 404

@inventory_bp.route('/inventory', methods=['POST'])
def add_item():
    """Add a new inventory item"""
    data = request.get_json()
    
    if not data.get('name') or not data.get('barcode'):
        return jsonify({'error': 'Name and barcode are required'}), 400
    
    inventory = current_app.config['INVENTORY']
    id_counter = current_app.config['ID_COUNTER']
    
    # Check if barcode already exists
    if any(item.barcode == data['barcode'] for item in inventory):
        return jsonify({'error': 'Item with this barcode already exists'}), 409
    
    new_item = InventoryItem.from_dict(data, id_counter)
    inventory.append(new_item)
    current_app.config['ID_COUNTER'] += 1
    
    return jsonify(new_item.to_dict()), 201

@inventory_bp.route('/inventory/<int:id>', methods=['PATCH'])
def update_item(id):
    """Update an existing inventory item"""
    data = request.get_json()
    inventory = current_app.config['INVENTORY']
    item = next((item for item in inventory if item.id == id), None)
    
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    
    # Update fields if provided
    if 'name' in data:
        item.name = data['name']
    if 'barcode' in data:
        # Check if new barcode already exists
        if any(i.barcode == data['barcode'] and i.id != id for i in inventory):
            return jsonify({'error': 'Barcode already exists'}), 409
        item.barcode = data['barcode']
    if 'price' in data:
        item.price = data['price']
    if 'stock' in data:
        item.stock = data['stock']
    if 'description' in data:
        item.description = data['description']
    if 'brand' in data:
        item.brand = data['brand']
    if 'category' in data:
        item.category = data['category']
    
    return jsonify(item.to_dict()), 200

@inventory_bp.route('/inventory/<int:id>', methods=['DELETE'])
def delete_item(id):
    """Delete an inventory item"""
    inventory = current_app.config['INVENTORY']
    item = next((item for item in inventory if item.id == id), None)
    
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    
    inventory.remove(item)
    return jsonify({'message': 'Item deleted successfully'}), 200

@inventory_bp.route('/inventory/fetch/<barcode>', methods=['GET'])
def fetch_product(barcode):
    """Fetch product details from external API by barcode"""
    product_data = OpenFoodFactsAPI.fetch_product_by_barcode(barcode)
    if product_data:
        return jsonify(product_data), 200
    return jsonify({'error': 'Product not found'}), 404

@inventory_bp.route('/inventory/fetch/name/<string:name>', methods=['GET'])
def fetch_product_by_name(name):
    """Fetch product details from external API by name"""
    product_data = OpenFoodFactsAPI.fetch_product_by_name(name)
    if product_data:
        return jsonify(product_data), 200
    return jsonify({'error': 'Product not found'}), 404

@inventory_bp.route('/inventory/fetch-and-add/<barcode>', methods=['POST'])
def fetch_and_add_product(barcode):
    """Fetch product from external API and add to inventory"""
    product_data = OpenFoodFactsAPI.fetch_product_by_barcode(barcode)
    if not product_data:
        return jsonify({'error': 'Product not found in external API'}), 404
    
    inventory = current_app.config['INVENTORY']
    id_counter = current_app.config['ID_COUNTER']
    
    # Check if barcode already exists
    if any(item.barcode == barcode for item in inventory):
        return jsonify({'error': 'Item with this barcode already exists'}), 409
    
    new_item = InventoryItem(
        id=id_counter,
        name=product_data['name'],
        barcode=product_data['barcode'],
        price=0.0,
        stock=0,
        description=product_data.get('description'),
        brand=product_data.get('brand'),
        category=product_data.get('category')
    )
    
    inventory.append(new_item)
    current_app.config['ID_COUNTER'] += 1
    
    return jsonify(new_item.to_dict()), 201