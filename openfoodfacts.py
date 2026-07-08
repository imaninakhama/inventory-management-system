import requests

class OpenFoodFactsAPI:
    BASE_URL = "https://world.openfoodfacts.org/api/v0/product"
    
    @staticmethod
    def fetch_product_by_barcode(barcode):
        """Fetch product details from OpenFoodFacts API using barcode"""
        try:
            response = requests.get(f"{OpenFoodFactsAPI.BASE_URL}/{barcode}.json")
            response.raise_for_status()
            data = response.json()
            
            if data.get('status') == 1:
                product = data.get('product', {})
                return {
                    'name': product.get('product_name', 'Unknown Product'),
                    'barcode': barcode,
                    'brand': product.get('brands', 'Unknown Brand'),
                    'category': product.get('categories', 'Unknown Category'),
                    'description': product.get('generic_name', 'No description available')
                }
            return None
        except requests.RequestException as e:
            print(f"Error fetching product: {e}")
            return None
    
    @staticmethod
    def fetch_product_by_name(name):
        """Fetch product details from OpenFoodFacts API using product name"""
        try:
            search_url = "https://world.openfoodfacts.org/cgi/search.pl"
            params = {
                'search_terms': name,
                'search_simple': 1,
                'action': 'process',
                'json': 1,
                'page_size': 1
            }
            response = requests.get(search_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if data.get('products') and len(data['products']) > 0:
                product = data['products'][0]
                return {
                    'name': product.get('product_name', 'Unknown Product'),
                    'barcode': product.get('code', ''),
                    'brand': product.get('brands', 'Unknown Brand'),
                    'category': product.get('categories', 'Unknown Category'),
                    'description': product.get('generic_name', 'No description available')
                }
            return None
        except requests.RequestException as e:
            print(f"Error fetching product: {e}")
            return None