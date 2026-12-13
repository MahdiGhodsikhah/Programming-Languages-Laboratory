products = [
    ("Laptop", 30000000),
    ("Mouse", 500000),
    ("Keyboard", 1500000),
    ("Monitor", 8000000)
]

sorted_products = sorted(
    products,
    key=lambda product: product[1]
)

for product in sorted_products:
    print(product)
