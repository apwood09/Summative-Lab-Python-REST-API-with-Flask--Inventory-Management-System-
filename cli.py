# command line interface: interact with running APIx

import argparse
import requests 

BASE_URL = "http://127.0.0.1:5000/inventory"

def main(): 
    parser = argparse.ArgumentParser(description="Inventory Managment CLI")
    subparsers = parser.add_subparser(dest="command")

    # add item
    parser_add = subparsers.add_parser("add")
    parser_add.add_argument("--name", required=True)
    parser_add.add_argument("--barcode", required=True)
    parser_add.add_argument("--price", type=float, default=0.0)
    parser_add.add_argument("--stock", type=int, default=0)

    # list items
    subparsers.add_parser("list")

    # update item 
    parser_update = subparsers.add_parser("update")
    parser_update.add_argument("id", type=int)
    parser_update.add_argument("--price", type=float)
    parser_update.add_argument("--stock", type=int)

    # delete item 
    parser_delete = subparsers.add_parser("delete")
    parser_delete.add_argument("id", type=int)

    args = parser.parse_args()
    
    try: 
        if args.command == "add": 
            payload = {"name": args.name, "barcode": args.barcode, "price": args.price, "stock": args.stock}
            res = requests.post(BASE_URL, json=payload)
            print(res.json())
        
        elif args.command == "list": 
            res = requests.get(BASE_URL)
            for item in res.json(): 
                print(item)
        
        elif args.command == "update": 
            payload = {}
            if args.price is not None: payload['price'] = args.price
            if args.stock is not None: payload['stock'] = args.stock
            res = requests.patch(f"{BASE_URL}/{args.id}", json=payload)
            print(res.json())
        
        elif args.command == "delete": 
            res = requests.delete(f"{BASE_URL}/{args.id}")
            print(res.json())
        
        else: 
            parser.print_help()

    except requests.ConnectionError: 
        print("Error: Could not connect to API. Is app.py running?")

if __name__ == "__main__"
    main()