# Inventory Management System

A Flask-based REST API with CLI interface for managing inventory with OpenFoodFacts API integration. Built for Flatiron School Summative Lab.

## Overview

This inventory management system provides a complete solution for e-commerce inventory management including:

- RESTful API for CRUD operations on inventory items
- Integration with OpenFoodFacts API for real-time product data lookup by barcode or name
- Command-line interface for easy inventory management
- Comprehensive test suite covering API routes, external API integration, and CLI interactions

## Technologies

- Python 3.12+
- Flask 3.x
- Requests 2.31+
- Pytest 9.x
- OpenFoodFacts API

## Features

### Flask REST API Routes

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/inventory` | Fetch all inventory items |
| GET | `/inventory/<id>` | Fetch a single item by ID |
| POST | `/inventory` | Add a new inventory item |
| PATCH | `/inventory/<id>` | Update an existing item |
| DELETE | `/inventory/<id>` | Delete an item |
| GET | `/inventory/fetch/<barcode>` | Fetch product details from OpenFoodFacts by barcode |
| GET | `/inventory/fetch/name/<name>` | Fetch product details from OpenFoodFacts by name |
| POST | `/inventory/fetch-and-add/<barcode>` | Fetch product from OpenFoodFacts and add to inventory |

### CLI Commands

1. View all items
2. View item by ID
3. Add new item
4. Update item
5. Delete item
6. Fetch product from API (by barcode)
7. Fetch and add product from API (by barcode)
8. Exit

## Installation

1. Clone the repository:
```bash
git clone https://github.com/imaninakhama/inventory-management-system.git
cd inventory-management-system
```

2. Install dependencies:
```bash
pip install flask pytest requests
```

## Usage

### Start the Flask API Server

```bash
python app.py
```

The server will run on `http://localhost:5000`.

### Run the CLI Interface

```bash
python cli.py
```

### Run the Test Suite

```bash
python -m pytest test/ -v
```

## Project Structure

```
inventory-management-system/
├── app.py                  # Flask application entry point
├── routes.py               # API route definitions (blueprint)
├── inventory.py            # InventoryItem model class
├── openfoodfacts.py        # OpenFoodFacts API integration
├── cli.py                  # CLI interface for interacting with the API
├── Pipfile                 # Pipenv dependencies
├── README.md               # Project documentation
└── test/
    ├── test_api.py         # Tests for Flask API routes
    ├── test_openfoodfacts.py  # Tests for OpenFoodFacts API integration
    └── test_cli.py         # Tests for CLI interface
```

## API Usage Examples

### Add an item
```bash
curl -X POST http://localhost:5000/inventory \
  -H "Content-Type: application/json" \
  -d '{"name":"Milk","barcode":"123456789","price":3.99,"stock":50}'
```

### Fetch product from OpenFoodFacts
```bash
curl http://localhost:5000/inventory/fetch/737628064502
```

### Fetch and add product to inventory
```bash
curl -X POST http://localhost:5000/inventory/fetch-and-add/737628064502
```

## Testing

The project includes a comprehensive test suite with 35 tests covering:

- **API routes** (7 tests): CRUD operations including duplicate barcode handling
- **CLI interface** (18 tests): All menu options, error handling, and edge cases
- **OpenFoodFacts API** (6 tests): Barcode lookup, name search, error handling, and not-found cases

Run tests with:
```bash
python -m pytest test/ -v
```

## Git Workflow

This project uses a branching strategy with separate branches for different features:

- `main` - Stable, production-ready code
- `feature/api-routes` - Flask routing and CRUD implementation
- `feature/external-api` - OpenFoodFacts API integration
- `feature/cli` - CLI interface development
- `feature/testing` - Test suite implementation

## License

This project is part of the Flatiron School Summative Lab.