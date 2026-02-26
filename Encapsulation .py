class Computer:
    def __init__(self):
        # private attribute
        self.__max_price = 50000

    # method to display selling price
    def sell(self):
        print(f"Selling Price: {self.__max_price}")

    # setter method to change private attribute
    def setMaxPrice(self, price):
        self.__max_price = price


# creating object
c = Computer()

# display original price
c.sell()

# trying to change price directly (this will NOT change the private variable)
c.__max_price = 70000
c.sell()   # price will remain unchanged

# using setter to update price
c.setMaxPrice(70000)
c.sell()   # price updates successfully