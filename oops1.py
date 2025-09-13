# class pen():
#     brand="cello"
#     cost="five"
#     colour="Green"
#     def write(self,):
#         print("this pen is writing")
#     def notwrite(self,):
#         print("This pen is not writing written it.")
# cello_pen=pen()
# print(cello_pen.brand)
# print(cello_pen.colour)
# print(cello_pen.cost)
# cello_pen.write()
# cello_pen.notwrite()
'''here i am  program using opps concept here are steps i used 
1.creating class 2.listed attributes i needed .
3.writing function normally using def and then continued ny conditions.
4.after writing the required conditions assaiging the class to object
obj_name=classname():
5.now we have to display using print.
6.obj_name.attribute.
7.for functions use obj_name.function_name 
so,the following condtions and tehre outputs are printed.
self is mandatory .It is used to access all attributes ,methods in current class.'''


#ATM  code using opps concept.

# balance=10000
# class ATM():
#     def __init__(self):
       
#        self.pin=int(input("enter three digit  pin"))
#     def menu(self,):
#         while  True:
#             print("press 1 to deposit your money.")
#             print("press 2 to withdraw money.")
#             print("press 3 to check your balance. ")
#             print("press 4 to print bill. ")
#             print("press 5 to exit .")

#             press=int(input("choose a number."))
#             if press == 1:
#                 self.deposit()
#             elif press == 2:
#                 self.withdraw() 
#             elif press == 3:
#                 self.check_balance()
#             elif press == 4:
#                 self.bill()
#             elif press == 5:
#                 print("Thankyou") 
#                 break
#             else:
#                 print("enter a valid number from menu")

#     def deposit(self,):
#         global balance
#         amount=int(input("enter the amount you want to deposit."))
#         balance += amount
#         print(f"you have deposited {amount:.2f} ")
#         print(f"Your account balance is {balance:.2f}")
    
#     def withdraw(self,):
#         global balance
#         amount=int(input("enter the amount you want to withdraw."))
#         balance -= amount
#         print(f"you have withdrawn {amount:.2f}.")
#         print(f"Your account balance is {balance:.2f}")
    
#     def check_balance(self):
#         print(f"your account balance is {balance:.2f}.")
#     def bill(self,):
#         print("_____bill______")
#         print(f"----your bill ---- " )
#         print(f"your balance is {balance:.2f}.")
#         print("_____ END______")
        
            
    
# user=ATM()
# user.menu()
# user.deposit()
# user.withdraw()
# user.bill()

# '''. Base Features You Can Build:
# Feature	What to Learn
# Show menu items	Printing data, formatting
# Take order	Input + store in list
# Calculate bill	Loops, calculations
# Print receipt	Method + formatting
# Exit program	Control flow'''

# order ={
#     "veg pasta":180,
#     "veg pizza":220,
#     "veg hotdog":150,
#     "strwberry smooty":250,
#     "cholacte shake":250,
#     "oreo shake" :250

# }
# class Shanmukha():
    
#     def __init__(self):
#         self.name=input("please enter your name .")
#     order ={
#     "veg pasta":180,
#     "veg pizza":220,
#     "veg hotdog":150,
#     "strwberry smooty":250,
#     "cholacte shake":250,
#     "oreo shake" :250

# }
#     ordered_items=[]
#     def start(self,):

#         while True:
            
#             print("1. Show Menu")
#             print("2. Order Item")
#             print("3. Print Bill")
#             print("4. Exit")

            
#             choose=int(input("press any key to continue..."))
#             if choose ==1:
#                 self.menu()
#             elif choose==2:
#               self.take_order()
#             elif choose == 3:
#                self.bill()
#             elif choose == 4:
#                 print("Thankyou for visting .Have a grateday!")
#                 break
#             else:
#               print("Invalid input .Enter valid number.")
#             def menu(self,):
#                 print("Menu")
#                 for item,price in self.order.item():
#                  print(f"{item}:{price}")
#             def order(self,):
#                global ordered_items
#             item =input("enter the item you need .")
#             if item in self.order:
#              self.ordered_items.append(item)
#              print(f"{item}  is added .")
#             else:
#              print(f"Sorry ,{item} is not avalilable")
#             def bill(self,):
#              global ordered_items
#             total=0
#             print("__bill__")
#             for item in self.ordered_items():
#              price=self.items[item]
#              total  += price
#              print(f"yout total bill is {total:.2f}")


# user=Shanmukha()
# user.menu()
# user.order()
# user.bill()

'''
Build a Cinema Ticket Booking class with:

show_movies()

book_ticket()

print_ticket()

# exit'''
# list1=["Evil Dead1","Evil Dead2","Irruta","Time","sangatamilan"]
class Book_Ur_show():
    def __init__(self):
        self.movies=["Evil Dead1","Evil Dead2","Irruta","Time","sangatamilan"]
        self.booked_movies=[]
        
    def movie_list(self):
        for ch in self.movies:
          print(ch)
    def book(self):
        name=input("enter movie name").lower()
        if name in self.movies:
            self.booked_movies=name
            print(f"This movie {name} is available.")
        else:
            print("sorry this movie is not playing now.")
    def print_ticket(self,):
        for ch in self.movies:
         print("--ticket--")
         print(f"your ticket for {ch} is booked")
         print("___Enjoy the mocie... .")
    def start(self,):
        while True:
            print("choose 1 to show movies.")
            print("choose 2 to book a ticket")
            print("choose 3 to print your ticket.")
            print("choose 4 to Exit.")
            choose=int(input("choose a number:"))

            if choose == 1:
                self.movie_list()
            elif choose == 2:
                self.book()
            elif choose ==3:
                self.print_ticket()
            elif choose ==4:
                print("Thankayou.vist aaagain!!")
                break
            else:
                print("Invalid number!!!")
book_Now=Book_Ur_show()
book_Now.start()
