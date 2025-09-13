# #ATM  code using opps concept.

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
        
            
    
# # user=ATM()
# # user.menu()

# class ATM2(ATM):
#     def __init__(self):
#         self.pin = 122
#     def verify(self,):
#         enter_pin=int(input("enter the 3 digit pin :"))
#         if enter_pin == self.pin:

#             print("Successful . You can continue your trascation")
#             self.menu()
#         else:
#             print("Invalid pin.Enter valid pin/check pin you have entered.")
# user1=ATM2()
# user1.verify()
# # user=ATM()
# # user.menu()

class Book_Ur_show():
    def __init__(self):  #using init to decalre attributes.
        self.movies=["Evil Dead1","Evil Dead2","Irruta","Time","sangatamilan","Inception", "Interstellar", "The Dark Knight", "Avengers: Endgame", "Titanic",
    "Baahubali", "Pushpa", "RRR", "Arjun Reddy", "Sita Ramam",
    "Master", "Vikram", "Thunivu", "Mersal", "Kaithi",
    "Frozen", "Moana", "Toy Story", "Finding Nemo", "Kung Fu Panda"]
        self.booked_movies=[]  #to store the selected movies
        
    def movie_list(self):  #method to dispaky movielist
        for ch in self.movies:
          print(ch)
    def book(self):  #method to book
        name=input("enter movie name").capitalize()
        if name in self.movies:
            self.booked_movies.append(name)
            print(f"This movie {name} is available.")
        else:
            print("sorry this movie is not playing now.")
    def ticket_bill(self,):
        print("__YOUR BILL__")
        print("Pay 250 rupees to book your ticket.")
    def print_ticket(self,):
        for ch in self.booked_movies:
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
                self.ticket_bill()
            elif choose ==4:
                 self.print_ticket()
            elif choose == 5:
                print("Thankayou.vist aaagain!!")
                break
            else:
                print("Invalid number!!!")
# book_Now=Book_Ur_show()
# book_Now.start()
class cal(Book_Ur_show):
    def __init__(self):
        super().__init__()
        self.snacks={"corn": 200, "puff": 500,"Chips": 20,
    "Chocolate": 40,
    "Cookies": 30,
    "Juice": 25,
    "Popcorn": 35}
        self.orderd_snk = []
    def display_menu(self):
        print("__MENU__")
        for item,price in self.snacks.items():
            print(f"{item}:{price}")
    def order(self,):
        snack=input("enter the item you need:")
        if snack in self.snacks:
            self.orderd_snk.append(snack)
            print(f"Item {snack} is added to your cart.")
        else:
            print("Sorry We are running out of this item.")
    def cal(self,):
        total=0
        for item in self.orderd_snk:
            total += self.snacks[item]
            print("____BILL____")
            print(f"Your total price is {total:.2f}")
            print("_____THANKYOU_____")
    def snack_menu(self):
        while True:
            print("Snack Ordering Menu:")
            print("1. Show Snack Menu")
            print("2. Order Snack")
            print("3. Print Bill")
            print("4. Exit Snack Menu")
            choice = int(input("Enter choice: "))

            if choice == 1:
                self.display_menu()
            elif choice == 2:
                self.order()
            elif choice == 3:
                self.cal()
            elif choice == 4:
                break
            else:
                print("Invalid choice.")

    def start(self):
        while  True:
            
            print("Main Menu:")
            print("1. Movie Booking")
            print("2. Snack Ordering")
            print("3. Exit Entire System")
            choose=int(input("choose a number:"))
           
            
            if choose == 1:
                super().start()
            elif choose == 2:
                self.snack_menu()
            elif choose == 3:
                print("Thankyou .")
                break
            else:
                print("Invalid input.")

    


                
add=cal()
add.start()