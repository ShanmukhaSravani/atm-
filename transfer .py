# val=0                              #declaring a variable to store sum value
# i=0                                  #declaring the index value
# number=[25,30,20,40,15,25]              #given list 
# while i<len(number):               #using while loop satisfy condition index value is less than length of list.
#     val += number[i]               #value is storing sum val + item value
#     if val > 100:                   #condition that sum > 100 .
#         print("sum exceeded")         #printing summ > 100.
#         break                         #if condition is true it breaks the loop immediately
         
        
#     i += 1                          # iteration by 1and again loop follows.
# print("total sum",val)                #printing the total out of the loop.
       
''' Problem 2: Using continue in a For Loop
Write a Python script that uses a for loop to iterate through numbers from 1 to
600. Print only the odd numbers, skipping the even ones using the continue
statement.'''

# for i in range(1,601): #using for loop to gernaerate the required sequence
#     if i % 2 == 0:      # we need odd so using even condition and it passes odd only stops even num as we use contine transfer statement
#         continue
#     print(i,end=",")         #printing the number inside the loop to print all odds.end="," used bcoz it prints side by side separating by ','.

'''Using pass in Conditional Statements
Quiz and Coding Exercise 1
Write a Python script that checks if a number is even or odd. If the number is
even, print "Even"; if odd, do nothing (use the pass statement).'''

# num=int(input("enter a number:")) #taking input from user 
# if num % 2 == 0:                   #writing the condition for even using if condition
#     print("even number")            #printing even numbers
# else:                               #using else condition 
#     pass                             #using pass for odd

'''Write a Python script that iterates through a list of words. If the word is "break,"
exit the loop using the break statement. If the word is "skip," skip the rest of the
code for the current iteration using the continue statement. For any other word,
print the word.'''

elements=["hi","hello","hi","break","good","skip","pass"]
for item in elements:
    if item == "break":
        break
    elif item == "skip":
        continue
    else:
        print(item)


'''Password Retry Loop
Ask the user for a password until they type "open123".

If the password is incorrect, continue the loop.

If correct, break and print "Access granted".'''
# password=input("enter your password")
# if password != "Sravani@44":
#     print("sorry,try again")
#     continue
    
    
    
# else:
#     print("login successfull")
#     break
numbers=[12,15,18,25,48,101,30,33]
for i in numbers:
    if i % 6 == 0:
        continue
    elif i >100 :
        break
    else:
        print(i)




        ,