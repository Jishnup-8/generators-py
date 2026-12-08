#

# yield => pause / genearte
# next => resume 

# def number():
#     yield 1
#     yield 2
#     yield 3
#     yield 4

# gen = number()    # create generator
# print(next(gen))


# Decorators   is a function that add extra functionality to another function wihtout changing its original code .

# def greet_decorator(func):
#     def wrapper():
#         func()
#         print('world')
#     return wrapper

# # @greet_decorator
# # def greet() :
# #     print('hello')

# @greet_decorator
# def display():
#     pass

# # greet()
# display()

# iterator 
# An iterstor is an object that allows you to acces elements one by one using the next ()
# function

fruits = ['apple' , 'orange', 'kiwi', 'bananan']

it = iter (fruits)
print(next(it))

print(next(it))
# print(next(it))
# print(next(it))




