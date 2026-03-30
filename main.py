from product import Product
from product_manager import ProductManager

x = ProductManager()

x.add_product(Product("Keyboard", 100, 50))
x.add_product(Product("Mouse", 80, 100))
x.add_product(Product("Headphones", 250, 5))


x.display_info()
x.display_total_value()

from cart import Cart
y = Cart()
y.add_to_cart(x.products[0])
y.add_to_cart(x.products[2])
y.add_to_cart(x.products[1])

y.display_cart()
y.calculate_total()
