data = [
    {"name": "Order 1", "items": [
        {"sku": "A1", "price": 89.99, "weight": "2.5", "tags": ["fragile", "electronics"]},
        {"sku": "A2", "price": 24.5, "weight": "12", "tags": ["heavy"]},
    ]},
    {"name": "Order 2", "items": [
        {"sku": "B1", "price": 12.0, "weight": "0.4", "tags": ["perishable"]},
    ]},
    {"name": "Order 3", "items": [
        {"sku": "C1", "price": 35.0, "weight": "1.2", "tags": ["fragile"]},
        {"sku": "C2", "price": 18.75, "weight": "8", "tags": ["gift", "heavy"]},
    ]},
    {"name": "Order 4", "items": [
        {"sku": "D1", "price": 249.0, "weight": "5.1", "tags": ["electronics", "fragile"]},
        {"sku": "D2", "price": 9.99, "tags": ["gift"]},
        {"sku": "D3", "price": 15.0, "weight": "0.3", "tags": ["perishable", "gift"]},
    ]},
    {"name": "Order 5", "items": [
        {"sku": "E1", "price": 55.0, "weight": "20", "tags": ["heavy"]},
    ]},
    {"name": "Order 6", "items": [
        {"sku": "F1", "price": 7.5, "weight": "0.1", "tags": ["gift"]},
        {"sku": "F2", "price": 129.0, "tags": ["electronics"]},
    ]},
    {"name": "Order 7", "items": [
        {"sku": "G1", "price": 42.0, "weight": "3.3", "tags": ["fragile", "gift"]},
        {"sku": "G2", "price": 19.99, "weight": "6", "tags": ["heavy", "perishable"]},
        {"sku": "G3", "price": 3.5, "weight": "0.2", "tags": ["perishable"]},
    ]},
    {"name": "Order 8", "items": [
        {"sku": "H1", "price": 300.0, "weight": "15", "tags": ["electronics", "fragile", "heavy"]},
    ]},
    {"name": "Order 9", "items": [
        {"sku": "I1", "price": 22.0, "weight": "1.0", "tags": ["gift"]},
        {"sku": "I2", "price": 64.0, "weight": "9.5", "tags": ["heavy", "fragile"]},
    ]},
]

for order in data:
    for items in order['ietms']:
        if "electronics" in item['tags']:
            print(order)