"""
Can you change the values inside a 
list which is contained in 
set S? 
s = {8, 7, 12, "Harry", [1,2]}

"""

s={8, 7, 12, "Harry", [1,2]}

# A list cannot be stored inside a set because lists are mutable.
# Sets can only contain hashable elements.
# Therefore, this code will produce a TypeError.

#TypeError: unhashable type: 'list'


print(s)