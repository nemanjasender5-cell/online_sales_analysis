from product import Product
class ProductManager():
    def __init__(self):
        self.products = []
    def add_product(self, product):
        self.products.append(product)
    def display_info(self):
        for product in self.products:
            print("--------------------")
            product.display_info()
            print("--------------------")
    def display_total_value(self):
        total = sum(product.price * product.quantity for product in self.products)
        print(f"Total value: {total}") 
        print("--------------------") 
    def remove_product(self, name):
        self.products = [product for product in self.products if product.name != name]


        

             
