# Important

# Abstraction
# Hiding the implementation details of a class and
# only showing the essential features to the user.

class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.clutch = True
        self.acc = True
        print("car starting..")

car1 = Car()
car1.start()

# in this we hind all info about clutch and acc what do
# only show essential info


# Encapsulation
# Wrapping data and functions into a single unit (object).
# what we do thats all encapsulation
# created class and write attr and method in class

#practice

class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    #debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs", amount, "was debited")
        print("total balance = ", self.get_balance())

    #credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs", amount, "was credited")
        print("total balance = ", self.get_balance())

    def get_balance(self):
        return self.balance

acc1 = Account(10000, 12345)
acc1.debit(1500)
acc1.credit(700)
acc1.credit(65000)
acc1.debit(12000)