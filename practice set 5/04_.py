"""
Write a program to find whether a given username contains 
less than 10 characters 
or not.

"""

user = input("Enter your username: ")

if len(user) < 10:
    print("Username contains fewer than 10 characters.")
else:
    print("ALL IS WELL ! ")
