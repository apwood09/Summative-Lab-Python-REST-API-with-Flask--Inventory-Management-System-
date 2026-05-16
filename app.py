# core application: handles CRUD 

from flask import Flask, request, jsonify
from external_api import fetch_product_details

app = Flask(__name__)

# temp storage 
inventory = []
current_id = 1

@app.route('/inventory', methods=['GET'])
def get_all_items(): 
    return jsonify(inventory), 200

@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id): 
    item = next((i for i in inventory if i['id'] == item_id), None)
    if item: 
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@app.route('/inventory', methods=['POST'])
def add_item(): 
    global current_id
    data = request.get_json()

    if not data or 'name' not in data or 'barcode' not in data: 
        return jsonify({"error": "Missing required fields (name, barcode)"}), 400

    # fetch additional data: API
    external_api = fetch_product_details(data['barcode'])

    new_item = {
        "id": current_id, 
        "name": data['name'], 
        "barcode": data['barcode'], 
        "price": data.get('price', 0.0), 
        "stock": data.get('stock', 0), 
        "external_info": external_api
    }

    inventory.append(new_item)
    current_id += 1
    return jsonify(new_item), 201

@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id): 
    item = next((i for i in inventory if i['id'] == item_id), None)
    if not item: 
        return jsonify({"error": "Item not found"}), 404
    
    data = request.get_json()
    if 'price' in data:
        item['price'] = data['price']
    if 'stock' in data: 
        item['stock'] = data['stock']
    
    return jsonify(item), 200

@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id): 
    global inventory
    initial_length = len(inventory)
    inventory = [i for i in inventory if i['id'] != item_id]

    if len(inventory) < initial_length: 
        return jsonify({"message": "Item deleted"}), 200
    return jsonify({"error": "Item not found"}), 404

if __name__ == '__main__': 
    app.run(debug=True)