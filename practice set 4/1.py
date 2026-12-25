"""
Write a program to create a dictionary of Hindi words with values as their 
English translation.
Provide user with an option 
to look it up!

"""


word = {
    "Pani": "Water",
    "Aag": "Fire",
    "Hawa": "Air",
    "Dost": "Friend"
}

q = input("Enter a Hindi word (first letter capital): ").capitalize()
print(word.get(q))





