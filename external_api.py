# handles fetching data: OpenFoodFacts
import requests

def fetch_product_details(barcode): 
    """fetch products details: barcode"""
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try: 
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('status') == 1:
                product = data.get('product', {})
                return {
                    "api_name": product.get("product_name", "Unknown"),
                    "api_brand": product.get("brands", "Unknown"),
                    "api_category": product.get("categories", "Unknown").split(',')[0]
                }
    except requests.RequestException: 
        pass
    return None 