# Simple E-Commerce Backend in Python
# Built by Selin Mary V

products = [
{"id": 1, "name": "Mobile Phone", "price": 15999},
{"id": 2, "name": "Laptop", "price": 45999},
{"id": 3, "name": "Headphones", "price": 1999},
]

cart = []

def show_products():
print("--- Our Products ---")
for p in products:
print(f"{p['id']}. {p['name']} - Rs. {p['price']}")

def add_to_cart(product_id):
for p in products:
if p['id'] == product_id:
cart.append(p)
print(f"Added {p['name']} to cart")
return
print("Product not found")

def show_cart():
print("--- Your Cart ---")
total = 0
for item in cart:
print(f"{item['name']} - Rs. {item['price']}")
total += item['price']
print(f"Total: Rs. {total}")

# Test the shop
show_products()
add_to_cart(1)
add_to_cart(3)
show_cart()
