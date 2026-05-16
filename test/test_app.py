import pytest 
from app import app
from unittest.mock import patch 

@pytest.fixture 
def client(): 
    app.config['TESTING'] = True
    with app.test_client() as client:
        # reset inventory 
        import app as my_app
        my_app.inventory = []
        my_app.current_id = 1
        yield client

@patch('app.fetch_product_details')
def test_add_item(mock_fetch, client): 
    # mock external API response 
    mock_fetch.return_value = {"api_name": "Test Cola", "api_brand": "TestBrand"}

    response = client.post('/inventory', json={
        "name": "Cola", 
        "barcode": "12345689", 
        "price": 1.50, 
        "stock": 100
    })

    assert response.status_code == 201
    data = response.get_json()
    assert data['name'] == "Cola"
    assert data['external_info']['api_brand'] == "TestBrand"

def test_get_inventory(client):
    client.post('/inventory', json={"name": "Water", "barcode": "000", "price": 1.0})
    response = client.get('/inventory')
    assert response.status_code == 200
    assert len(response.get_json()) == 1

def test_update_item(client):
    client.post('/inventory', json={"name": "Water", "barcode": "000", "price": 1.0, "stock": 10})
    response = client.patch('/inventory/1', json={"stock": 20})
    assert response.status_code == 200
    assert response.get_json()['stock'] == 20

def test_delete_item(client): 
    client.post('/inventory', json={"name": "Water", "barcode": "000", "price": 1.0})
    response = client.delete('/inventory/1')
    assert response.status_code == 200

    # verify deletion 
    response = client.get('/inventory/1')
    assert response.status_code == 404