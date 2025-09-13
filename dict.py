'''ask 1: Dictionary Update
Write Python code to add a new key-value pair to the following dictionary:
my_dict = {'name': 'python', 'age': 25}
# Your code here
# Output should be: {'name': 'python', 'age': 25, 'city': 'we
st godavari'}'''
# my_dict = {'name': 'python', 'age': 25}
# #key="city"  
# #value="Nellore"
# key=input("enter a parameter")
# value=input('enter data')
# my_dict[key]=value
# print(my_dict)
'''Task 2: Dictionary Access
Write Python code to access and print the value associated with the key 'price' in
the following dictionary:
Dictionary Quiz: 2
product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1
200}
# Your code here
# Output should be: 1200'''
# product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1200}
# print(product_info["price"])   #to print the value directly we use dict_name["key"] prints value.

''' Dictionary Removal
Write Python code to remove the key-value pair with the key 'city' from the
following dictionary:
my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# Your code here
# Output should be: {'name': 'John', 'age': 30}'''
# my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# print(my_dict.pop("city")) # to delete a particular value we use pop("key").it result the value deleted
# print(my_dict)
# Write Python code to print all the keys present in the following dictionary:
# my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
# Your code here
# Output should be: ['name', 'age', 'city']
# my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
# print(my_dict.keys())
#Write Python code to print all the values present in the following dictionary:
# my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# print(my_dict.values())   # to get key,pair values  from the dict we use dict_name.items()
#Dictionary Update
#Write a Python script that updates a dictionary with a new key-value pair.
# d={
# "fruits"  : "Mango"
# }
# print("add more values to your dictionary")
# key=input("enter the category")
# value=input("enter the type")
# print("updating .....")
# d[key]=value
# print(d)
#Write a Python script that accesses and prints the value associated with a specifickey in a dictionary.
# my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# print(my_dict["age"])
#Write a Python script that removes a key-value pair from a dictionary.
# my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# print(my_dict.pop("name"))
#Write a Python script that prints all the keys present in a dictionary.
my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
print(my_dict.keys())
print(my_dict.values())