class Cart:
    def __init__(self):
        self.cart = [{"name":"mobile","price":20000}]   
        print(self.cart) 
    def add_product(self):
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        size  = input("Enter product size: ") 
        color=input("enter my color:")

        product = {
            "name": name,
            "price": price,
            "size":size,
            "color":color
        }

        self.cart.append(product)
        print("Product added successfully")

    def remove_product(self):
        name = input("Enter product name to remove: ")
        for product in self.cart:
            if product["name"] == name or ["name1"]:
                self.cart.remove(product)
                print("Product removed successfully")
                return
        print("Product not found")

    def view_cart(self):
        if not self.cart:
            print("Cart is empty")
        else:
            print("\nProducts in Cart:")
            for product in self.cart:
                print(f"{product['name']} - ₹{product['price']}")

    def total_price(self):
        total = 0
        for product in self.cart:
            total += product["price"]
        print("Total amount:", total)


cart = Cart()

while True:
    print(" Online Cart")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. View Cart")
    print("4. Total Price")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        cart.add_product()
    elif choice == 2:
        cart.remove_product()
    elif choice == 3:
        cart.view_cart()
    elif choice == 4:
        cart.total_price()
    elif choice == 5:
        print("Thank you for shopping!")
        break
    else:
        print(" no choice")
        