"""
If the names of 2 friends are same; what will happen to the 
program in problem 6?
"""

friends = {}

name = input("Enter your name: ")
lang = input("Enter your favorite language: ")
friends.update({name: lang})

name = input("Enter your name: ")
lang = input("Enter your favorite language: ")
friends.update({name: lang})

name = input("Enter your name: ")
lang = input("Enter your favorite language: ")
friends.update({name: lang})

name = input("Enter your name: ")
lang = input("Enter your favorite language: ")
friends.update({name: lang})

print(friends)


#till  we dont get key same the program will run whenn we 
#will get key same the program will get update 
#because we have used update method 
#eg at 2 key : value   rohan : js
#at at 4 key : value    rohan : c++ 
# we will get out put as rohan : c++ not rohan js due to we have use update methode 

# The program runs normally even if the same name is entered again.
# When a duplicate key is entered, the update() method replaces
# the old value with the new value.

# Example:
# Second entry: {"Rohan": "JavaScript"}
# Fourth entry: {"Rohan": "C++"}

# Final output: {"Rohan": "C++"}
# The old value "JavaScript" is replaced by "C++"
# because we have used the update() method.

