from product import Product
from product_manager import ProductManager

x = ProductManager()

x.add_product(Product("Laptop", 1000, 5))
x.add_product(Product("Phone", 800, 10))
x.add_product(Product("Tablet", 2500, 50))


x.display_info()
x.display_total_value()