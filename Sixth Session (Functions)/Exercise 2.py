products = [
    {"name": "Book", "price": 50000},
    {"name": "Pen", "price": 10000},
    {"name": "Bag", "price": 200000},
    {"name": "Pencil", "price": 5000}
]

sorted_products = sorted(
    products,
    key=lambda product: product["price"]
)

for product in sorted_products:
    print(product)
