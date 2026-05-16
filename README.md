# Python REST API with Flask- Inventory Management System 

A Flask-based REST API and CLI tool for managing retail inventory,  with the OpenFoodFacts API to auto-fill product details based on barcodes.

## Installation
1. Clone the repository:
   ```bash```
   git clone <your-repo-url>
   cd inventory_management

2. Create a virtual environment
    ```bash```
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`

3. Install dependencies:
      ```bash```
      pip install -r requirements.txt

## Running The API
     ```bash```
    python app.py

## CLI Usage 
    open new terminal while API is running 
    <br>
    Add Item: python cli.py add --name "Spread" --barcode "3017620422003" --price 4.99 --stock 50
    <br>
    List Items: python cli.py list
    <br>
    Update price or stock: python cli.py update 1 --price 5.50 --stock 45
    <br>
    Delete item: python cli.py delete 1

## Running Test
     ```bash```
     python -m pytest test/test_app.py