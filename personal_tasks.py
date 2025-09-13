#Write a program that counts how many even and odd numbers are in a list.
# count1=0
# count2=0
# list=[1,2,3,4,5,6,7,8,9]
# for i in list:
#     if i % 2 == 0:
#         count1 += 1
        
#     else:
#         count2 += 1
        
        
# print("even numbers=",count1)
# print("odd numbers",count2)

#Task: Find the sum of all numbers between 1 and 100 that are divisible by 3 or 5.
# #Task: Ask the user for a number and check if it is a prime number.
# num=int(input("enter a number:"))
# if num <=1:

#     print(f"nope {num} is a prime one")
# else:
#     is_prime=True
#     for i in range(2,num):
#         if num % i == 0:
#             is_prime = False
#             break
           
# if is_prime:
#     print("yes it is prime")
# else:
#     print("not prime sorry try again")


#strings practice
#Check if a String is a Palindrome

# count vowels in a string.
# string=input("enter a string:")
# a=string.lower()
# a.strip()
# vowels="aeiou"
# count=0
# for char in string:
#     if char in vowels:
#         count += 1
# print(f"vowels present in {a} is {count}")
#Remove Duplicate Characters from a String
# a="hi i am  madhu".lower()
# b=""
# for char in a:
#     if char not in b:
#         b += char
# print(b)   
# 
#       Reverse Each Word in a Sentence
a=[10,4,7,25,3]
b=sorted(a)
for i in a:
    print(a[i-1])

