# arr=[10,20,30,40,10,20,30,60]
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i]==arr[j]:
#            print (arr[i]) ##find the duplicate values


# arr=[12,13,44,10,66,90,12,2,3,1,34,12,44]
# freq={}
# for i in arr:
#     if i in freq:
#         freq[i]=freq[i]+1
#     else:
#         freq[i]=1
# print(freq) # frequency in an array


# prices=[7,1,5,3,6,4]
# min_price=prices[0]
# profit=0
# for i in range(1,len(prices)):
#     if prices[i]<min_price:
#         min_price=prices[i]
#     current_profit=prices[i]-min_price
#     if current_profit>profit:
#         profit=current_profit
# print(profit)   ###finding profit 


# class student:
#     def __init__(self, name, roll_number, marks):
#         self.name=name
#         self.roll_number=roll_number
#         self.marks=marks
#     def display(self):
#         print("student.name:",self.name)
#         print("student.roll_number:",self.roll_number)
#         print("student.marks:",self.marks)

# s1 = student("Sai", 21, 99)
# s2 = student("Lucky", 23, 98)
# s3 = student("Priya", 24, 88)

# s1.display()
# s2.display()
# s3.display()  



# class employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def display(self):
#         print("employee.name:",self.name)
#         print("employee.salary:",self.salary)
# class developer(employee):
#     def __init__(self,name,salary,programming_language):
#         super().__init__(name,salary)
#         self.programming_language=programming_language
#     def show(self):
#          self.display()
#          print("developer.programming_language:",self.programming_language)
# d1=developer("sai",50000,"python")
# d1.show()


# class BankAccount:
#     def __init__(self):
#         self.__balance=1000
#     def deposit(self,amount):
#         self.__balance=self.__balance+amount
#         print("deposit:",amount)
#     def withdraw(self,amount):
#         if amount<=self.__balance:
#             self.__balance=self.__balance-amount
#             print("withdraw:",amount)
#         else:
#             print("insufficient:",amount)
#     def display(self):
#         print("current balance:",self.__balance)
# b1=BankAccount()
# b1.deposit(500)
# b1.withdraw(200)
# b1.display() #encapsulation






