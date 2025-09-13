'''You are given a string sentence . Print the characters at even indices.
Example:
sentence = "Python is amazing"
# Output: "Pto saaig"'''
# sentence="python is amazing"
# print(sentence[: : 2])

#You are given a string s . Replace all spaces in the string with underscores (_ )and print the modified string.
#Example:
#s = "Python is fun and powerful"
# Output: "Python_is_fun_and_powerful"
# s = "Python is fun and powerful"
# print(s.replace(" ","_"))
#You are given a string s . Check if the string contains only digits.
#Example:
# s = "1234"
# if s.isdigit():
#     print("yes its a digit")
# else:
#     print("nope not a digit")
'''You are given a string s . Print the string in reverse order
s = "Python is amazing"
# Output: "gnizama si nohtyP'''
# s = "Python is amazing"
# print(s[ : : -1])
'''you are given a string s . Capitalize the first letter of each word in the string and print the modified string.
s = "python programming is fun"
# Output: "Python Programming Is Fun"'''
# s = "python programming is fun"
# print(s.title())

#or
s = " hi i am shanmulkha"

s = s.strip()                           # Step 1: Remove any extra spaces from the start or end
words = s.split()                         # Step 2: Split into words
capitalized_words = [word.capitalize() for word in words]    # Step 3: Capitalize each word
result = " ".join(capitalized_words)  # Step 4: Join the words back into a sentence
print(result)# Step 5: Print the result
