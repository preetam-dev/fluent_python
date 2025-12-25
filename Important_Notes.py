#1. Dunder Method
# Function with '__' before and after is called Dunder Method
# __init__
# __import__



#2. Elipssis represent -> '...'

#3. So does collection which contains __contains__ give you O(log n) or faster time for searchin an item?
''' Yes — if you implement it efficiently.

Examples:
Sets
set.__contains__ uses hashing → O(1) average

Dicts
dict.__contains__ also uses hashing → O(1) average

Lists
Lists do not implement __contains__.
So in on a list is always O(n).
'''

#4. Use of  __repr__ 

'''
The __repr__ special method is called by the repr built-in to get the string represen‐
tation of the object for inspection. Without a custom __repr__, Python’s console
would display a Vector instance <Vector object at 0x10e100070>.
'''

#5. “What is the difference between __str__ and __repr__ in Python?” 

#6 Python types implemented in C
'''
list,tuple,str,dict,set,bytes,range,memoryview
These are NOT implemented using Python classes.
They are built using fast, low-level C code inside the CPython interpreter.

▶️ Why does Python use C under the hood?
Because C is:
    extremely fast
    very close to the computer’s memory
    more efficient for low-level operations
    allows Python to remain easy to use, while still fast
'''