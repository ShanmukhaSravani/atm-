'''Create a program that manages a dictionary of word meanings. The program should allow users to perform the following actions:
1. Add a Word: Allow users to add new words along with their meanings to the dictionary.
2. Search for Meaning: Enable users to search for the meaning of a word in the dictionary.
3. Display All Words: Provide an option to display all words and their meanings currently stored in the dictionary.
4. Update Meaning: Implement a feature to update the meaning of an existing word in the dictionary. After updating, display the updated meaning.
5. Delete Word: Implement a feature to delete a word and its meaning from the dictionary. Confirm the deletion and handle cases where the word doesn't
Ensure the program handles invalid inputs gracefully. Use a while loop to keep the program running until the user chooses to exit.'''

dictionary={}
while True:
    print("1.add a word and meaning")
    print("2.search for a word")
    print("3.display all the words")
    print("4.Upadte meaning of word")
    print("5.Delete a word and its meaning")
    print("6.Exit")

    choose=input("choose a number.")
    if choose == "1":
        word=input("enter the word you want to add in to dictionary:")
        meaning=input("enter it's meaning.")
        dictionary[word] = meaning
        print("successfully added your word")
    elif choose == "2":
        word=input("enter the word that you want to see the meaning :")
        if word in dictionary:
            print(f"{word} = {meaning}")
        else:
            print(f"Sorry {word} not found in dictionary")
    elif choose == "3":
        if not dictionary:
            print("No words present")
        else:
            print("Displaying all the words and meanings:")
            for word, meaning in dictionary.items():
                print(f"{word} = {meaning}")

    elif choose =="4":
        word=input("enter a word you need to update")
        print(f"{word} = {meaning}")
        new_mean=input("enter new meaning:")
        dictionary[word] = new_mean
        print(f"updated meaning of {word} is {new_mean}")
    elif choose =="5":
        if not dictionary :
            print("dictionary is empty:")
        else:
            word=input("enter the word that is to be deleted")
            if word in dictionary:
                del dictionary[word]
                print("deleted the word")
            else:
                print(f"deleted the word {word}")

    elif choose == "6":
        print("you have exited the loop. Good bye")
        break
    else:
        print("not valid number,Enter valid option:")

        


        
    
        

