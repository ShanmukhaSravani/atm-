'''Reverse List:
Write Python code to reverse the order of elements in the given list my_
list.
Print the reversed list.
my_list = [10, 20, 30, 40, 50, 11]
# Your code here
# Output should be: [11,50,40,30,20,10]'''
# list=[11,50,40,30,20,10]
# print("print thr reversed list is here.",list[: : -1])
# lst=[11,50,40,30,20,10] # .reverse() method to reverse a list in place  
# lst.reverse()
# print(lst)
'''Common Elements:
Given two lists list1 and list2 , find and print the common elements between
them.
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]'''

# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]
# for i in list1 :
#     if i in list2:
#         print(i)
'''Unique Elements:
Create a new list unique
_
list containing only the unique elements from the
given list original
_
list . Print the unique list.
original_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]'''
# O_lst=[1, 2, 2, 3, 4, 4, 5]
# lst=[]
# for i in O_lst:
#     if i not in lst:
#         lst.append(i)
# print(lst)

          

''' Remove Duplicates:
Remove duplicate elements from the given list duplicated
_
list and print the list
without duplicates while preserving the order.
duplicated_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]'''

#O_lst=[1, 2, 2, 3, 4, 4, 5]
# lst=[]
# for i in O_lst:
#     if i not in lst:
#         lst.append(i)
# print(lst)
#Write a Python script that concatenates two lists and prints the result.

# list1=[1,2,3,4]
# list2=[4,5,6,"hi"]
# lst=list1 + list2
# print(lst)
#Write a Python script that removes the elements at even indices from a list.

# l=[]
# list=[1,2,3,4,5,6,7,8,9,10]
# for i in range(len(list)):
#     if i % 2 != 0:
#         l.append(list[i])
# print(l)

'''Write a Python script that inserts the numbers 10, 11, and 12 at the beginning of
a list'''
# list=[1,2,3,4,5,6,7,8]
# list.insert(0,10)
# list.insert(1,11)
# list.insert(2,12)
# print(list)

# list=[1,2,3,4,5,6,7,8]
# list[:0]=[10,11,12]          # [:0  this is slice method use to add elements in the starting of list]
# print(list)

#list compression
#Square Numbers: Create a list of squares of numbers from 1 to 10.

# list=[i*i for i in range(1,11)]    #list compreshension is a method where we can write code in single line ''' new_list=[out needed/expression for iterable in iterations if condition]
# print(list)                                 # print(new_list)''''''

#Even Numbers: Generate a list of even numbers from 1 to 20.
#new_lst=[i for i in range(1,21) if i % 2 == 0]
#print(new_lst)

#
#Words Lengths: Given a list of words, create a list containing the lengths of each word.
#words = ["apple", "banana", "cherry","date"]
#ll=[len(i) for i in words ]   #using list comprehension new-list =[expression(output needed) for i in list ]
#print(ll)
a=[]
words = ["apple", "banana", "cherry","date"]
for i in words:
    a.append(len(i))
print(a)
    
