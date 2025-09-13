#Write Python code to find and print the intersection of the following two sets:
# Your code here
# Output should be: {4, 5}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1.intersection(set2) )
print(set1 & set2 )
#Write Python code to find and print the union of the following two sets:
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1 | set2) #or we can use set1.union(set2)
# Output should be: {1, 2, 3, 4, 5, 6, 7, 8}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1.difference(set2))
print(set1 - set2)
# Output should be: {1, 2, 3}
#Write Python code to find and print the symmetric difference of the followingtwo sets:
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1.symmetric_difference(set2))
# Output should be: {1, 2, 3, 6, 7, 8}
#Write Python code to check if the element 3 is present in the set my_set :
my_set = {1, 2, 3, 4, 5}
print(3 in my_set)
# Output should be: True

s={1,2.2,3,"hi",(1,2)}
p={1,2,"hi",4+4j}
print(s.intersection(p))  # &
print(s.union(p)) # |
print(s.difference(p))  #-
print(s.symmetric_difference(p))  #^