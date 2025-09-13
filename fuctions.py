# def name(a,b):
#     print("My name is somanadh",a)
#     print("hii ",b)
#     print(a+b)
#     print(a)
# name(10,2)

# def add(a,b):
#     return a+b
# def sub(a,b):
#     a-b
# def div(a,b):
#     a/b

# for i in range(1,2):
#    print(add(2,3))
# #importing modules
# import math
# print(int(math.sqrt(25)))
# print(math.sub(2,10))

# def select(a,b):
#     print([a+b,a-b,a/b,a//b,a%b])
# select(5,3)   
balance=100000
def deposit():
    global balance
    amount=int(input("enter amount you want to deposit:"))
    if amount <= 0:
        print("enter valid amount .")
    else:
        balance += amount
        # print(f"yor balnce is {}")
        print(f"your acount XXXX is credited with ₹{amount:.2f}")
        print(f"your total existing balance is ₹{balance:.2f}")
def save():
    global balance
    amount=float(input("enter amount you want to save:"))
    balance += amount 
    print(f"You have added ₹{amount:.2f}to your account")
    print(f"your total existing balance is ₹{balance:.2f}")
def withdraw():
    global balance
    amount=float(input("enter amount you want to withdraw:"))
    balance -= amount
    if amount <=0:
        print("enter a valid amount.")
    elif amount >= balance :
        print("your balance is insufficent or no minimum balance insufficient.2")  
    else:

         print(f"you have withdrawn ₹{amount:.2f} from your account")
         print(f"your existing balance is ₹{balance:.2f}")
def balance_enquire():
    global balance
    print(f"your account balance is ₹{balance:.2f}")


def menu():
    print("choose 1 for deposit option")
    print("choose 2 for saving option")
    print("choose 3 for withdraw option")
    print("choose 4 for checking balance option")
    print("choose 5 to exit your transaction.")

while True:

    menu()
    choose=input("choose your option")
    
    if choose=="1":
        deposit()
    elif choose=="2":
        save()
    elif choose=="3":
        withdraw()
    elif choose=="4":
        balance_enquire()
    elif  choose=="5":
        print("thankyou visit again .")
        break
    else:
        print("choose a valid function.")
        

