# try:
#     num1=int(input("enter a number"))
#     num2=int(input("enter a number"))
#     print(num1+num2)
#     print(num1-num2)
#     print(num1/num2)
#     print(num1*num2)
# except:
#     print("enter valid input as mentioned")

# try:
#     num1=int(input("enter a number"))
#     num2=int(input("enter a number"))
#     print(num1+num2)
#     print(num1-num2)
#     print(num1/num2)
#     print(num1*num2)
# except Exception as s:
#     print(s)
    
#value error 
# try:
#     n1=int(input("enter a num"))
#     print(n1)
# except ValueError as e:
#     print(f"ValueError : {e}")
# try:
#     list1=[1,2,3]
#     print(list1[5])
# except ValueError as p:
#     print(f"ValueError : {p}")
# try:
#     list1=[1,2,3]
#     print(list1[5])
# except Exception as p:
#     print(p)

#file not found error
try:
    with open("Python.txr","r") as file:
        contents = file.read()
except ValueError as p:
    print(f"ValueError : {p}") 