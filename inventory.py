class InventoryItem:
    def __init__(self, id, name, barcode, price, stock, description=None, brand=None, category=None):
        self.id = id
        self.name = name
        self.barcode = barcode
        self.price = price
        self.stock = stock
        self.description = description
        self.brand = brand
        self.category = category
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'barcode': self.barcode,
            'price': self.price,
            'stock': self.stock,
            'description': self.description,
            'brand': self.brand,
            'category': self.category
        }
    
    @classmethod
    def from_dict(cls, data, id):
        return cls(
            id=id,
            name=data.get('name'),
            barcode=data.get('barcode'),
            price=data.get('price'),
            stock=data.get('stock'),
            description=data.get('description'),
            brand=data.get('brand'),
            category=data.get('category')
        )