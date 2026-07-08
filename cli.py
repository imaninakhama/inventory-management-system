import requests
import json

class InventoryCLI:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def run(self):
        """Main CLI loop"""
        print("\n=== Inventory Management System CLI ===\n")
        while True:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.view_all_items()
            elif choice == '2':
                self.view_item_by_id()
            elif choice == '3':
                self.add_item()
            elif choice == '4':
                self.update_item()
            elif choice == '5':
                self.delete_item()
            elif choice == '6':
                self.fetch_from_api()
            elif choice == '7':
                self.fetch_and_add_from_api()
            elif choice == '8':
                print("Exiting CLI...")
                break
            else:
                print("Invalid choice. Please try again.")
    
    def display_menu(self):
        """Display the main menu"""
        print("\n--- Menu ---")
        print("1. View all items")
        print("2. View item by ID")
        print("3. Add new item")
        print("4. Update item")
        print("5. Delete item")
        print("6. Fetch product from API (by barcode)")
        print("7. Fetch and add product from API (by barcode)")
        print("8. Exit")
    
    def view_all_items(self):
        """Fetch and display all inventory items"""
        try:
            response = self.session.get(f"{self.base_url}/inventory")
            if response.status_code == 200:
                items = response.json()
                if items:
                    print("\n--- Inventory Items ---")
                    for item in items:
                        print(f"ID: {item['id']}, Name: {item['name']}, "
                              f"Barcode: {item['barcode']}, Price: ${item['price']}, "
                              f"Stock: {item['stock']}")
                else:
                    print("No items in inventory.")
            else:
                print(f"Error: {response.status_code}")
        except requests.RequestException as e:
            print(f"Error connecting to server: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def view_item_by_id(self):
        """Fetch and display a specific item by ID"""
        try:
            item_id = input("Enter item ID: ").strip()
            if not item_id.isdigit():
                print("Invalid ID. Please enter a number.")
                return
            
            response = self.session.get(f"{self.base_url}/inventory/{item_id}")
            if response.status_code == 200:
                item = response.json()
                print("\n--- Item Details ---")
                for key, value in item.items():
                    print(f"{key.capitalize()}: {value}")
            elif response.status_code == 404:
                print("Item not found.")
            else:
                print(f"Error: {response.status_code}")
        except requests.RequestException as e:
            print(f"Error connecting to server: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def add_item(self):
        """Add a new item to inventory"""
        try:
            print("\n--- Add New Item ---")
            name = input("Product name: ").strip()
            barcode = input("Barcode: ").strip()
            
            if not name or not barcode:
                print("Name and barcode are required.")
                return
            
            try:
                price = float(input("Price: ").strip())
                stock = int(input("Stock quantity: ").strip())
            except ValueError:
                print("Invalid price or stock. Please enter valid numbers.")
                return
            
            description = input("Description (optional): ").strip()
            brand = input("Brand (optional): ").strip()
            category = input("Category (optional): ").strip()
            
            item_data = {
                'name': name,
                'barcode': barcode,
                'price': price,
                'stock': stock,
                'description': description or None,
                'brand': brand or None,
                'category': category or None
            }
            
            response = self.session.post(f"{self.base_url}/inventory", json=item_data)
            if response.status_code == 201:
                print("Item added successfully!")
                print(json.dumps(response.json(), indent=2))
            elif response.status_code == 409:
                print("Item with this barcode already exists.")
            else:
                print(f"Error: {response.status_code}")
                print(response.json())
        except requests.RequestException as e:
            print(f"Error connecting to server: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def update_item(self):
        """Update an existing item"""
        try:
            item_id = input("Enter item ID to update: ").strip()
            if not item_id.isdigit():
                print("Invalid ID. Please enter a number.")
                return
            
            # First check if item exists
            response = self.session.get(f"{self.base_url}/inventory/{item_id}")
            if response.status_code == 404:
                print("Item not found.")
                return
            elif response.status_code != 200:
                print(f"Error: {response.status_code}")
                return
            
            print("\n--- Update Item ---")
            print("Press Enter to keep current value.")
            
            current_item = response.json()
            name = input(f"Name ({current_item['name']}): ").strip()
            barcode = input(f"Barcode ({current_item['barcode']}): ").strip()
            price_input = input(f"Price ({current_item['price']}): ").strip()
            stock_input = input(f"Stock ({current_item['stock']}): ").strip()
            description = input(f"Description ({current_item.get('description', '')}): ").strip()
            brand = input(f"Brand ({current_item.get('brand', '')}): ").strip()
            category = input(f"Category ({current_item.get('category', '')}): ").strip()
            
            update_data = {}
            if name:
                update_data['name'] = name
            if barcode:
                update_data['barcode'] = barcode
            if price_input:
                try:
                    update_data['price'] = float(price_input)
                except ValueError:
                    print("Invalid price format.")
                    return
            if stock_input:
                try:
                    update_data['stock'] = int(stock_input)
                except ValueError:
                    print("Invalid stock format.")
                    return
            if description:
                update_data['description'] = description
            if brand:
                update_data['brand'] = brand
            if category:
                update_data['category'] = category
            
            if not update_data:
                print("No updates provided.")
                return
            
            response = self.session.patch(f"{self.base_url}/inventory/{item_id}", json=update_data)
            if response.status_code == 200:
                print("Item updated successfully!")
                print(json.dumps(response.json(), indent=2))
            elif response.status_code == 409:
                print("Barcode already exists for another item.")
            else:
                print(f"Error: {response.status_code}")
                print(response.json())
        except requests.RequestException as e:
            print(f"Error connecting to server: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def delete_item(self):
        """Delete an item from inventory"""
        try:
            item_id = input("Enter item ID to delete: ").strip()
            if not item_id.isdigit():
                print("Invalid ID. Please enter a number.")
                return
            
            # Confirm deletion
            confirm = input(f"Are you sure you want to delete item {item_id}? (y/N): ").strip().lower()
            if confirm != 'y':
                print("Deletion cancelled.")
                return
            
            response = self.session.delete(f"{self.base_url}/inventory/{item_id}")
            if response.status_code == 200:
                print("Item deleted successfully!")
                print(json.dumps(response.json(), indent=2))
            elif response.status_code == 404:
                print("Item not found.")
            else:
                print(f"Error: {response.status_code}")
                print(response.json())
        except requests.RequestException as e:
            print(f"Error connecting to server: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def fetch_from_api(self):
        """Fetch product details from external API"""
        try:
            barcode = input("Enter product barcode: ").strip()
            if not barcode:
                print("Barcode is required.")
                return
            
            response = self.session.get(f"{self.base_url}/inventory/fetch/{barcode}")
            if response.status_code == 200:
                product = response.json()
                print("\n--- Product Details ---")
                for key, value in product.items():
                    print(f"{key.capitalize()}: {value}")
            elif response.status_code == 404:
                print("Product not found in external API.")
            else:
                print(f"Error: {response.status_code}")
                print(response.json())
        except requests.RequestException as e:
            print(f"Error connecting to server: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def fetch_and_add_from_api(self):
        """Fetch product from API and add to inventory"""
        try:
            barcode = input("Enter product barcode: ").strip()
            if not barcode:
                print("Barcode is required.")
                return
            
            print("Fetching product from OpenFoodFacts API...")
            response = self.session.post(f"{self.base_url}/inventory/fetch-and-add/{barcode}")
            
            if response.status_code == 201:
                print("Product fetched and added to inventory successfully!")
                print(json.dumps(response.json(), indent=2))
            elif response.status_code == 404:
                print("Product not found in external API.")
            elif response.status_code == 409:
                print("Item with this barcode already exists in inventory.")
            else:
                print(f"Error: {response.status_code}")
                print(response.json())
        except requests.RequestException as e:
            print(f"Error connecting to server: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

def main():
    cli = InventoryCLI()
    cli.run()

if __name__ == "__main__":
    main()