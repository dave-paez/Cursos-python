class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
        self.is_active = True

    def deposit(self, amount):
        if self.is_active:
            self.balance += amount
            print(f"Se ha depositado {amount}.Saldo actual {self.balance}")
        else:
            print("No se puede depositar, cuenta inactiva")

    def withdraw(self, amount):
        if self.is_active:
            if amount <= self.balance:
                self.balance -= amount
                print("Has retirado {amount}. Saldo actual {sel.balance}")

    def deactivate_account(self):
        self.is_active = False
        print(f"La cuenta se ha desactivado")

    def activate_account(self):
        self.is_active = True
        print(f"La cuenta se ha activado")

acount1 = BankAccount("Dave", 1000)
acount2 = BankAccount("Juan", 500)

# Llamar los metodos

acount1.deposit(200)
acount2.deposit(100)
acount1.deactivate_account()
acount1.deposit(50)
acount1.activate_account()
acount1.deposit(50)
