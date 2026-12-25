"""
If languages of two friends are same; 
what will happen to 
the program 
in problem 6?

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


# Two or more friends can have the same favorite language.
# The program will run normally because dictionary values
# can be repeated, but keys must be unique.

# Example:
# {"Rohan": "Python", "Amey": "Python"}

# Both entries will be stored because their keys are different.