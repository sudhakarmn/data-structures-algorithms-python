#Python does not support method overloading in the traditional sense. Instead, it uses default arguments and variable-length arguments to simulate overloading

class Stock:
    def update_stock(self,item,quantity=None):
        if quantity is None:
            print(f"Checking stock for {item}.")
        else:
             print(f"Updating stock for {item} with quantity {quantity}.")

stock = Stock()
stock.update_stock('Laptop',50)
stock.update_stock('laptop')



#----------------------------------------------------------------

class Book:
    def __init__(self, pages):
        self.pages = pages

    def __add__(self, other):
        return self.pages + other.pages

b1 = Book(100)
b2 = Book(150)

print(b1 + b2)  # 250