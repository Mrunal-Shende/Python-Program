#Encapsulation
# class Account:
#     def __init__(self, userName, password):
#         self.__userName = userName
#         self.__password = password
#     def getdata(self):
#         self.__get_details__()
#     def __get_details__(self):
#         print(f"you userName: {self.__userName}")
#         print(f"you passwrod: {self.__password}")
# a1 = Account("Mrunal","1234")
# a1.getdata()

#create account class with 2 attributes- balance and accountno.
#create methods for debit(),credit(),balance() and print
class Account:
    def __init__(self, account_no, balance):
        self.__account_no = account_no
        self.__balance = balance

    def debit(self, amount):
        self.__balance -= amount

    def credit(self, amount):
        self.__balance += amount

    def getbalance(self):
        print(f"Account No: {self.__account_no}, Balance: {self.__balance}")

a1= Account("1234567890", 1000)
a1.credit(500)
a1.debit(200)
a1.getbalance()

#password should be hide
class Account:
    def _init_(self,acc,bal,password):
        self.__acc = acc
        self.bal= bal
        self.__password= password
    def debit(self,amount):
        if ( amount < self.bal ):
            self.bal=self.bal-amount
        else:
            print("Insufficient Balance") 
    def credit(self,amount):
        self.bal=self.bal+amount
    def display(self):
        print(f"your balance is {self.bal}")

a = Account(9999,100,"123")
a.display()
a.credit(10)
a.display()
a.debit(1000)
a.display()