"""
Skip value is also called step. It tells Python how many
positions to move forward or backward while selecting characters.

"""

name = "amey"

print(name[0:4:2])

"""
- Select a.
- Skip m.
- Select e.
- Skip y.

"""

#Output: ae


print(name[::1])  # amey
print(name[::2])  # ae
print(name[::3])  # ay



"""
. Negative step (backward ←)
A negative step moves from right to left.

"""

print(name[::-1])  # yema
print(name[::-2])  # ym
print(name[::-3])  # ya


