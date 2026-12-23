
#Check that a tuple type cannot be changed in python.

a = (10, 20, 30)
a[1] = 50
print(a)

"""
TypeError: 'tuple'
object does not support item 
assignment

"""
