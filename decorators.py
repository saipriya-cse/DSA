# def decorator(fun):
#     def wrapper():
#         print("before execution")
#         fun()
#         print("after execution")
#     return wrapper
# @decorator
# def display():
#    print("hello python")
# display()     #basic pgm


# def decorator(fun):
#     def wrapper(self):
#         print("before execution")
#         fun(self)
#         print("after execution")
#     return wrapper
# class student:
#   @decorator
#   def display(self):
#     print("hello python")
# s=student()
# s.display() #method decorator

# def my_decorator(cls):

#     cls.college = "ABC College"

#     return cls

# @my_decorator
# class Student:

#     def display(self):
#         print("Student Details")

# s = Student()

# s.display()

# print(s.college) # cls decorator

# def my_decorator(fun):
#     def wrapper(self):
#         print("welcome")
#         fun(self)
#         print("thankyou")
#     return wrapper
# class student:
#     @my_decorator
#     def display(self):
#         print("hello")
# s=student()
# s.display()#method decorator


# duck typing
# class Dog:
#     def sound(self):
#         print("barking")
# class Cat:
#     def sound(self):
#         print("meow ,meow")
# class duck:
#     def sound(self):
#         print("back back")
# def make_sound(typing):
#     typing.sound()
# d = Dog()
# c = Cat()
# du = duck()

# make_sound(d)
# make_sound(c)
# make_sound(du)  # duck typing

def decorator(fun):
    def wrapper(self):
        print("thanku")
        fun(self)
        print("welcome")
    return wrapper
class student:
    @decorator
    def display(self):
        print("hello")
s=student()
s.display()