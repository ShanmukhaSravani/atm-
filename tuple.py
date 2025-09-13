'''Create a Tuple: Write a program that creates a tuple containing three
elements: your name, your age, and your favorite color. Then print it'''
# mine=("shanmukha",22,"black")
# print(mine)
# print(type(mine))

'''Access Tuple Elements: Write a program that creates a tuple containing the
days of the week. Then, print the third element of the tuple'''
# D_I_W=("monday","tuesday","wednesday","Thursday","Friday","sat","sunday")
# print(D_I_W[3])

# odd=(1,3,5)
# even=(0,2,4)
# print(odd + even)
'''Tuple Unpacking: Write a program that defines a tuple containing the
dimensions of a rectangle (length and width). Then, unpack this tuple into
two variables and calculate the area of the rectangle.'''
# d=[(2,6),(5,10)]
# for i,j in d:
#     print(f"{i*j} is the length ")

# tuple_1=(1,2,2,"hello",[1,2],(1,2),{4,5,50})
# print("hello" in tuple_1)
# print([1,2] in tuple_1)
# print((1,2) in tuple_1)
# print({4,65} in tuple_1)


#MINI project
'''Write a Python program to generate a bill for a supermarket purchase. The
program should store the items and their prices in a list of tuples. It should
then iterate over this list to print out each item along with its price. Finally,
calculate and print the total cost of all the items
Sample Input:
items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]
Sample Output:
Item Price
--------------------
Apple 99.00
Banana 99.00
Milk 49.00
--------------------
Total 247.00 '''

# Displaying available items as a string
item_display_text = '''
Available Items:
----------------------------
"Basmati Rice (5 kg)"   : ₹450
"Toor Dal (1 kg)"       : ₹130
"Tata Salt (1 kg)"      : ₹25
"Aashirvaad Atta (5 kg)": ₹240
"Fortune Sunflower Oil (1 liter)": ₹120
"Milk (Amul - 1 liter)" : ₹60
"Eggs (1 dozen)"        : ₹85
...
'''

# Actual items and prices used in billing
Grocery = {
    "rice": 150,
    "dal": 100,
    "milk": 50,
    "eggs": 6,
    "meat": 300,
    "cleaner": 500
}

name = input("Enter your name please: ")
print(item_display_text)

total_price = 0
pricelist = []

while True:
    print("Choose 1 to Shop")
    print("Choose 2 to Exit and Print Bill")
    choose = input("Enter your choice: ")

    if choose == "1":
        order = input("Enter the item you want: ").lower()

        if order in Grocery:
            print(f"{order} added to your cart.")

            while True:
                quantity_check = input("Enter the quantity: ")
                if quantity_check.isdigit():
                    quantity = int(quantity_check)
                    break
                else:
                    print(" Please enter a valid number.")

            price = quantity * Grocery[order]
            pricelist.append((order, quantity, Grocery[order], price))
            total_price += price

        else:
            print(f" Sorry, we don't have '{order}' in our mart.")

    elif choose == "2":
        break
    else:
        print(" Invalid input. Enter 1 or 2.")

# Print Bill
if pricelist:
    print( "-"*30)
    print(f"Super Market Billing ------------------")
    print("-"*30)
    print(f"{'Item':15}{'Qty':>5}{'Price':>10}")
    print("-"*30)

    for item, qty, unit_price, item_total in pricelist:
        print(f"{item:15}{qty:5}{item_total:10.2f}")

    print("-"*30)
    print(f"{'Total':20}: ₹{total_price:.2f}")
    print(f"{name} Thank you for shopping with us!")
else:
    print(" You did not buy anything.")
