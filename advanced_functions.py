'''Advanced functions 
1.lambda function=(lambda aruguments: expression) .It is an anonymous function represented using lambda.for short functions
2.filter function:filter(function,iterable).Filter functions returns output when  specific function output is true.It takes only one iteration.
3.map function: map(function,iterable1, iterable 2,..).this function returns output for every iterable.it takes more than 1 iterable.'''

# result=(lambda a:a%2==0)
# print(result(50))

# print((lambda a,b,c :a+b+c) (1,2,2))
# print((lambda x,y:x//y)(30,5))


#filter condition
# def even(a):
#     return a%2==0
# data=[1,2,3,4,5,6,7,8,9,10]
# result=filter(even,data)
# print(list(result))

# list(map(lambda x: x * 2, [1, 2, 3]))
# def factorial(a):
#     result = 1
#     for i in range(1,a+1):
#         result *= i
#     print(result)
# factorial(4)
# def odd(a):
#     return a%2 !=0
# data=[1,2,3,4,5,6,7,8,9,10]
# result=filter(odd,data)
# print(list(result))

# Use map() when:
# You're transforming every item in a list.
#map(lambda x: x.upper(), ["apple", "ball"])
# Like: double, square, convert, upper-case, etc.
#  Use filter() when:
# You want to keep only certain items based on a condition.
# filter(lambda x: len(x) > 4, ["apple", "hi", "banana"])


# list_1=[1,2,3,4,5]
# list_2=[10,11,12,14]
# result=map(lambda a,b:(a*2,b*2) , list_1,list_2)
# print(list(result))
# p=["Apple","banana","Mango"]
# s=["sun","moon","saturn"]
# result=map(lambda i,ch:(len(i)>5,len(ch)>4),p,s)
# # print(list(result))
# print((lambda n:n**2) (50))
# print((lambda a,b:(a**2 + b**2 + 2*a*b)) (15,3))

# list_4=[10,11,12,13,14,15]
# list_5=[15,14,13,12]
# result=map(lambda i,j : (i>=10,j>=10),list_4,list_5)
# print(list(result))


# observations:
# lambda is used to write short codes, one-time operations.

# filter returns output only if the given function is true. Allows one iteration.

# map returns output for every iterable. One or more iterables can be used.

# Using map, if we pass 2 iterations, the output combines both index values in the same tuple.
#the output length is based on the shorter iterable  extra values from the longer one are ignored.


# advanced_function 2
# from functools import reduce
# reduce(function,iteration,initiation)
'''Write a Python function square_all(numbers) that takes a list of numbers as input
and returns a new list containing the square of each number in the input list.
Use the map() function with a lambda function to implement this.
Quiz Advanced Functions 1'''

# list_2=[1,2,3,4,5,6,7,8,9,10]
# result=map(lambda a:a**2,list_2)      #while using map and lambda a is directly taken from iteration 
# print(list(result))

'''Write a Python function filter_positive(numbers) that takes a list of numbers as
input and returns a new list containing only the positive numbers from the
input list. Use the filter() function with a lambda function to implement this.
'''
# list_1=[-1,-2,-3,-4,-5,-6,0,1,2,3,4,5,6,7,8,9,10]
# print(list((filter(lambda a:a>=0,list_1))))

'''write a Python function calculate_factorial(n) that calculates the factorial of a
given number n . Use the reduce() function with an appropriate lambda
function to implement this.'''
from functools import reduce
# n=5

# result=reduce(lambda a,b:a*b, range(1,n+1))
# print(result)

# from functools import reduce

# def factorial(n):
#     return reduce(lambda a, b: a * b, range(1, n + 1))

# print(factorial(5))
'''Write a Python function count_vowels(string) that takes a string as input and
returns the count of vowels (a, e, i, o, u) in the input string. Use the reduce()
function with an appropriate lambda function to implement this'''

# user=input("enter a word")
# result=reduce(lambda a,b :a+b , if ch = "a","e","i","o","u")

from functools import reduce

def count_vowels(string):
    vowels = "aeiouAEIOU"
    return reduce(lambda count, ch: count + (1 if ch in vowels else 0), string, 0)

print(count_vowels("Education"))  