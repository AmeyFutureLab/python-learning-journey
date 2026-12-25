"""
Create an empty dictionary. Allow 4 friends to enter their 
favorite language as value 
and use key as their names. 
Assume that the names 
are unique.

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