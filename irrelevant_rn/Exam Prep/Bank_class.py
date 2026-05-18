class BankAccount:
    def __init__(self,balance):
        self.c_balance = 0
        self.debt = 0
        self.credit = 100

    def balance(self):
        return self.c_balance 

    def available(self):
        if self.debt >= 100:
            return 0
        elif self.c_balance + self.credit > 0:
            av = self.c_balance + self.credit
        elif self.c_balance > 0:
            self.debt = self.c_balance
            self.credit = self.credit - self.debt
        return av

    def deposit(self, amount):
        self.c_balance += amount 

    
    def withdraw(self, amount):
        if self.available() < amount:
            raise AssertionError
            
        else: 
            self.c_balance -= amount
            if self.c_balance < 0:
                self.debt = self.c_balance
                self.credit = self.credit - self.debt
                print(self.credit, self.debt)
            

acc = BankAccount(100)
print('balance: ',acc.balance()) # prints ’0’
print('available: ', acc.available()) # prints ’100’
print('-------------------------------------')


acc.deposit(30) # balance: 30, available: 130 (illustration, no "print")

print('balance: ' , acc.balance())
print('available: ' , acc.available()) 
print('-------------------------------------')


acc.withdraw(40) # balance: -10, available: 90 (illustration, no "print") 

print('balance: ' , acc.balance())
print('available: ' , acc.available()) 
print('-------------------------------------')

acc.withdraw(91) # AssertionError

print('balance: ' , acc.balance())
print('available: ' , acc.available()) 
print('-------------------------------------')
