class drink:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class VendingMachine:
    def __init__(self):
        self.d1 = drink("Coke", 1.50)
        self.d2 = drink("Water", 1.00)
        self.d3 = drink("Ramune", 1.25)
        self.d4 = drink("Fanta", 1.75)
        self.d5 = drink("Sprite", 2.00)
        self.d6 = drink("Dr pepper", 1.50)
        self.drinks = [self.d1, self.d2, self.d3, self.d4, self.d5, self.d6]

    def run(self):
        while True:
            print("Choose a drink:")

            num = 1
            for x in self.drinks:
                print(num , x.name , x.price)
                num += 1


            choice = input("Enter number: ")

            if not choice.isdigit():
                print("Not a valid number")
                continue

            choice = int(choice)

            if choice < 1 or choice > 6:
                print("Not a valid number")
                continue

            bev = self.drinks[choice - 1]
            print("You picked", bev.name, "Price: $", bev.price)

            money = 0
            while money < bev.price:
                add = input("Insert money: ")
                try:
                    add = float(add)
                    money += add
                except:
                    print("Insert real money: ")

            print("Vending", bev.name)

            if money > bev.price:
                print("Change: $", money - bev.price)


machine = VendingMachine()
machine.run()
