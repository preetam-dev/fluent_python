'''
Built-In Sequences

1. Container Sequence - Can hold items of different types, including nested containers.
                        Some examples: list, tuple, and collections.deque

2. Flat Sequence - Hold items of one simple type. Some examples: str, bytes, and array.array.

A 'container sequence' holds references to the objects it contains, which may be of any
type, while a 'flat sequence' stores the value of its contents in its own memory space,
not as distinct Python objects.

3. Mutable Sequence - 
4. Immutable Sequence
'''

# --------------------------------------------------------------------------------------------------------

'''
What’s inside a Python float object?

A Python float is not just a number.
It contains:

1️⃣ ob_refcnt (8 bytes)

This tells Python how many variables are pointing to this object.

It’s used for garbage collection (Python frees the object when count becomes zero).

2️⃣ ob_type (8 bytes)

This is a pointer to the type information for the object.

Basically, it tells Python: “This thing is a float”.

3️⃣ ob_fval (8 bytes)

This is the actual number value stored as a C double (like 3.14).

So a Python float uses at least:

8 + 8 + 8 = 24 bytes
'''

# --------------------------------------------------------------------------------

'''
List Comprehensions and Generator Expressions

Key Difference 
Feature	List          Comprehension	         Generator Expression
Brackets	             [ ]	                       ( )
Stores all values?	     Yes	                        No
Memory usage	         High	                     Very Low
When values produced	 Immediately	             On demand
Example	              [x*x for x in nums]	     (x*x for x in nums)

'''

# List comprehension
squares = [x*x for x in range(5)]
# Result: [0, 1, 4, 9, 16]
print(squares)

# Generator expression
squares_gen = (x*x for x in range(5))
print(next(squares_gen))
print(next(squares_gen))
# Result: nothing yet (lazy)

# ----------------------------------------------------------------------------------------------------

# Local Scope Within Comprehensions and Generator Expressions
#IMP#
'''🎯 SUPER SIMPLE RULE (Beginners’ version)
Use   List comprehension	                  Use Generator expression
      When you need the list later	          When you don’t need the list, just need values one-by-one
      When memory is not an issue	          When memory matters
      You want to index or modify the list	  You only want to loop through data'''

# ✔ For-loop — modifies outer variable
x = 10
for x in range(3):
    pass
print(x)   # 2


# ✔ List comprehension — outer x untouched
x = 10
_ = [x for x in range(3)]
print(x)   # 10


# ✔ Generator — outer x untouched
x = 10
_ = (x for x in range(3))
print(x)   # 10


# ----------------------------------------------------------------------------------------------------

# Walrus operator :=
# Normal behavior (no walrus)
for x in range(3):
    pass
print(x)  # leaks (for-loop)

[x for x in range(10)]
print(x)  # DOES NOT leak

# Walrus behavior
[x := n for n in range(30)]
print(x)  


# ➡️ x leaks because := is treated as a real assignment in outer scope.


# ----------------------------------------------------------------------------------------------------

#List comprehension vs filter & map

#using listcomp
symbols = "abcdefghi"
list_char = [ord(symbol) for symbol in symbols if ord(symbol) > 100]
print(list_char)

#using filter/map
list_char1 = list(filter(lambda c: (c) > 100, map(ord, symbols)))
print(list_char1)


# ----------------------------------------------------------------------------------------------------
# Example 2-4. Cartesian product using a list comprehension
colors = ['black', 'white']
sizes = ['S', 'M', 'L']
combinations = [(color, size) for color in colors for size in sizes]
print(combinations)


# ----------------------------------------------------------------------------------------------------
# list generator
# Example 2-5. Initializing a tuple and an array from a generator expression

'''The key point: PARENTHESES around generator expressions
✔ Rule:

If a generator expression is the only argument in a function call →
👉 You don’t need parentheses around the generator.

If the generator expression is one of several arguments →
👉 You must use parentheses.'''

num_tuple = tuple(ord(symbol) for symbol in symbols)
#tuple only take one argu so no need of extra parenthesis 

import array
array.array('I', (ord(symbol) for symbol in symbols))
'''array.array() takes TWO arguments:
'I' → type code
The iterable of numbers

Because there are two arguments, Python needs parentheses to know:
where the second argument (the generator) starts
where it ends'''

colors = ['black', 'white']
sizes = ['S', 'M', 'L']
for shirt in (f'{color} {size}' for color in colors for size in sizes) :
    print(shirt)


# ----------------------------------------------------------------------------------------------------
# Tuples Are Not Just Immutable Lists

# 1. Tuples can be used like “records”
# A tuple can store different pieces of information together — like a record or a row in a database.
# 👉 Each position has meaning. Order matters.
city_info = ("Tokyo", 2003, 32450, 0.66, 8014)
'''This means:
Index 0 → city name = "Tokyo"
Index 1 → year = 2003
Index 2 → population = 32450
Index 3 → change = 0.66
Index 4 → area = 8014
If you change the order → meaning is destroyed.'''

# 2. Tuples are different from lists
'''A tuple:
has fixed size
is immutable
so you can treat it as a “record”'''

# 3. You can unpack tuple fields easily
# Unpacking = assigning each item to a variable in one line.
city, year, pop, chg, area = ("Tokyo", 2003, 32450, 0.66, 8014)
'''Now:
city = "Tokyo"
year = 2003
pop = 32450
… etc.
✨ Easy & clean — no need to do tuple[0], tuple[1] etc.'''

# 4. Tuples inside lists behave like rows
traveler_ids = [
    ('USA', '31195855'),
    ('BRA', 'CE342567'),
    ('ESP', 'XDA205856')
]# Each tuple = (country_code, passport_number)


# 5. Sorting works on tuples
# Sorting compares first element, then second.
sorted(traveler_ids)
# Output:
# ('BRA', 'CE342567')
# ('ESP', 'XDA205856')
# ('USA', '31195855')


# 6. Tuple unpacking inside a loop
# If you only want the first field:
for country, _ in traveler_ids:
    print(country)
# Output:
# USA
# BRA
# ESP


# ----------------------------------------------------------------------------------------------------
# Tuples as Immutable Lists

#1. changing reference for any tuple
tuple1 = ('a', 'b', [1, 2])
tuple2 = ('a', 'b', [1, 2])
#compare tuple
print(tuple1 == tuple2)
#modify any tuple
tuple2[-1].append(11)
#compare tuple
print(tuple1 == tuple2)
print(tuple1)
print(tuple2)

#2. Tuples with mutable items can be a source of bugs
'''IMP -> an object is only hashable if its value cannot ever change. An unhasha‐
ble tuple cannot be inserted as a dict key, or a set element'''

#3. To chec if tuple has fixed value or not ?
def check_nature(object) :
    try :
        hash(object)
        return True
    except TypeError as ex:
        print(ex)
        return False
tuple1 = ('a', 'b', (1, 2))
tuple2 = ('a', 'b', [1, 2])
print(f"{tuple1} is fixed in nature : {check_nature(tuple1)}")
print(f"{tuple1} is fixed in nature : {check_nature(tuple2)}")

#4. Tuple vs list -  in terms of performance
'''Why Tuples Are Faster & More Efficient Than Lists (Explained Simply)

Tuples are often used like immutable lists, but they are faster.
Python core developer Raymond Hettinger explained why.

Let's break it down.

✅ 1. Creating a tuple needs fewer steps than creating a list
✔ What it means
When Python creates a tuple like this:

t = (1, 2, 3)
Python builds the entire tuple in one step.

But when creating a list:
l = [1, 2, 3]
Python:
pushes 1
pushes 2
pushes 3
then builds the list
This means more bytecode = slower.

✔ IMP  Example
Use dis (disassembler) to see bytecode:'''

import dis
dis.dis(lambda: (1, 2, 3))
dis.dis(lambda: [1, 2, 3])


'''You will see:
tuple: fewer instructions
list: more instructions
👉 Fewer instructions → faster execution

✅ 2. tuple(t) returns the SAME tuple; list(l) makes a NEW COPY
✔ What it means

If you convert a tuple to a tuple:
t = (1, 2, 3)
x = tuple(t)
# t and x are the same object. No copy happens.

# But converting a list to a list:
l = [1, 2, 3]
x = list(l)
# This creates a new list in memory.'''

t = (1,2,3)
print(tuple(t) is t)   # True → same object

l = [1,2,3]
print(list(l) is l)    # False → new object


''' 👉 Re-creating lists is more expensive.
👉 Tuples avoid unnecessary copying.

✅ 3. Tuples get EXACT memory size; lists get EXTRA room
✔ What it means

If you create a tuple:
(1, 2, 3)
Python allocates just enough memory for 3 elements.
Tuples don’t grow, so no need for extra space.

But lists reserve extra space for future .append() operations.
Example:
l = [1,2,3]
Python might allocate space for 6 items internally (depends on platform).

✔ Example: list over-allocates'''
import sys
print(sys.getsizeof((1,2,3)))  # tuple memory
print(sys.getsizeof([1,2,3]))  # list memory (larger)


'''You’ll see the list uses more bytes.

👉 Lists are bigger because they plan for growth.
👉 Tuples use less memory.

✅ 4. Tuples store items directly; lists store a pointer to items
✔ What it means

Inside memory:
A tuple stores item references in one continuous block.
A list stores a pointer to another array that holds the item references.

So lists have:
The list object
An array stored somewhere else
This extra level of indirection makes CPU caching less effective.

✔ Example (conceptually)
Tuple (direct):
[ 100 | 200 | 300 ]

List (indirect):
List → points to another array → [ 100 | 200 | 300 ]

The CPU works faster with the tuple’s contiguous memory block.
👉 Tuples = better cache locality = faster access.'''


#----------------------------------------------------------------------------------------------------
#Unpacking Sequences and Iterables
#1. Normal Unpacking
lax_coordinates = (23.89898, -45.99898)
latitude, longitude = lax_coordinates # unpacking
print(latitude, longitude, sep='::')

#2. Example -> swapping the values of variables without using a temporary variable:
a = 10
b = 20
b, a = a, b
print(a, b, sep=',')

#3. Meaning 1: Unpack a sequence when CALLING a function
def add(a, b, c):
    return a + b + c
print(add(1, 2, 3))
#what if you want to pass a seq with three element
# we can pass it using *
list = [1,2,3,]
print(add(*list))

#4. What does os.path.split() do?

'''It splits a file path into two parts:
- Directory path
- Last part (file or folder name)

For example:
os.path.split("/home/luciano/.ssh/id_rsa.pub")
returns: ('/home/luciano/.ssh', 'id_rsa.pub')


This is a tuple:
👉 (directory, last_part)

⭐ WHY does "id_rsa.pub" come out?
Because split() finds the last / in the path.
'''

# 5.Capture extra items (collect the rest)

a, b, *var = range(5)
print(a, b, var, sep= ",")

a, b, *var = range(3)
print(a, b, var, sep= ",")

a, b, *var = range(2)
print(a, b, var, sep= ",")

a, *var, b = range(5)
print(a, var, b, sep= ",")

*var, a, b = range(5)
print(var, a, b, sep= ",")

#6. Use * inside LIST/TUPLE/SET literals (NEW in Python 3.5 → PEP 448)
# 👉 You can use * to unpack inside a sequence literal.

#Using * inside a tuple literal
t = (*range(4), 4)
print(t)  # (0,1,2,3,4)

#Using * inside list literal
lst = [*range(4), 4]
print(lst)  # [0,1,2,3,4]

#Using * inside set literal
s = {*range(4), 4, *(5, 6, 7)}
print(s)  # {0,1,2,3,4,5,6,7}
#IMP ✔ This is flattening sequences directly into a new list/tuple/set.


#7.Using * multiple times in function calls
def fun(a, b, c, d, *rest): #here * used to grab excess argument
    return a, b, c, d, rest
result = fun(*[1, 2], 3, *range(4, 7)) # here * used to unpack
print(result)


#8. What Is Nested Unpacking?
'''When a tuple/list contains another tuple/list inside it,
you can unpack the inner parts too.'''
# Example:
metro_areas = [
    ('Tokyo', 'JP', 36.933, (35.689722, 139.691667)),
]

for name, _, _, (lat, lon) in metro_areas:
    print(name, lat, lon)
#  '_' means “I don’t care about this value”.


#-----------------------------------------------------------------------------------------------------
#Pattern Matching with Sequences

#1. What is Pattern Matching (match/case)?
'''Pattern matching was added in Python 3.10.
It is like super-powered unpacking + switch/case + conditional matching.

It allows Python to:
✔ Match complex data structures (lists, tuples, nested data)
✔ Extract values while matching
✔ Add conditions (guards)
✔ Match based on structure, types, shape'''

#2. Classic example: Robot commands

m1 = ['BEEPER', 440, 3]
m2 = ['NECK', 45]
m3 = ['LED', 1, 255]
m4 = ['LED', 1, 200, 100, 50]

class FakeLED:
    def set_brightness(self, ident, intensity):
        print(f"LED {ident} brightness set to {intensity}")

    def set_color(self, ident, r, g, b):
        print(f"LED {ident} color set to ({r}, {g}, {b})")


class Robot:
    def __init__(self):
        # create 10 fake LEDs
        self.leds = [FakeLED() for _ in range(10)]

    def beep(self, times, frequency):
        print(f"BEEPING {times} times at {frequency}Hz")

    def rotate_neck(self, angle):
        print(f"Rotating neck to {angle} degrees")

    def handle_message(self, message):
        match message:
            case ['BEEPER', frequency, times]:
                self.beep(times, frequency)

            case ['NECK', angle]:
                self.rotate_neck(angle)

            case ['LED', ident, intensity]:
                self.leds[ident].set_brightness(ident, intensity)

            case ['LED', ident, red, green, blue]:
                self.leds[ident].set_color(ident, red, green, blue)

            case _:
                raise Exception("Invalid command")


robot = Robot()

robot.handle_message(m1)
robot.handle_message(m2)
robot.handle_message(m3)
robot.handle_message(m4)

#3. Nexted Pattern Matching
metro_areas = [
 ('Tokyo', 'JP', 36.933, (35.689722, 139.691667)),
 ('Mexico City', 'MX', 20.142, (19.433333, -99.133333)),
 ('New York', 'US', 20.104, (40.808611, -74.020386)),
]

for record in metro_areas:
    match record:
        case [name, _, _, (lat, lon)] if lon <= 0:
            print(name, lat, lon)
        case ['Tokyo', _, _, (_, _)]:
            print(record)

#4. '_' in pattern matching
def test_pattern(message):
    match message:

        # Example: ignoring first 2 items
        case [_, _, x]:
            print(f"Wildcard example  extracting only: {x}")

        # Example: wildcard with mixed patterns
        case ["CMD", _, value]:
            print(f"Command matched! Value = {value}")

        # Example: wildcard matches everything
        case _: # here _ is equal to anything
            print("Wildcard catch-all: default case hit")

# Test input examples
msg1 = [10, 20, 30]
msg2 = ["CMD", 999, 42]
msg3 = ["ANYTHING", "ELSE"]
msg4 = [100, 200, 300, 400]
msg5 = ["CMD", "SKIP THIS", True]
# Running the function:
test_pattern(msg1)
test_pattern(msg2)
test_pattern(msg3)
test_pattern(msg4)
test_pattern(msg5)

#5. '*' in pattern matching
def handle(msg):
    match msg:

        # Pattern using * to collect middle items
        case [str(name), *_, (lat, lon)]:
            print(f"Name = {name}")
            print(f"Coordinates = lat={lat}, lon={lon}")

        case _:
            print("No match")

# Test messages
msg1 = ["Alice", 123, True, (33.9, -118.4)]
msg2 = ["Bob", (40.7, -74.0)]
msg3 = [100, 200, (10, 20)]  # will NOT match (first item not string)

handle(msg1)
handle(msg2)
handle(msg3)

#6. Use of as in pattern matching
def handle(msg):
    match msg:
        # Match: [name, something, something, (lat, lon)]
        # ALSO bind the tuple (lat, lon) to 'coord'
        case [name, _, _, (lat, lon) as coord]:
            print(f"Name: {name}")
            print(f"Latitude: {lat}")
            print(f"Longitude: {lon}")
            print(f"Full coordinate tuple: {coord}")

        case _:
            print("No match")


# Test message
msg = ["Alice", 123, True, (33.94, -118.40)]

handle(msg)


#-------------------------------------------------------------------------------------------------------
#Slicing

# 1. Why Python Slices Exclude the Last Index

'''Python slices follow the rule:
slice → [start : stop) → includes start, excludes stop
✔ Benefits
-Length becomes clear => range(3) → 0,1,2 → 3 items
- Easy to compute length => Length = stop - start
- Easy to split without overlap'''

l = [10, 20, 30, 40, 50, 60]
print(l[:3])   # first 3 items → [10, 20, 30]
print(l[3:])   # rest → [40, 50, 60]

# 2. Slice Objects
'''When you write: s[a:b:c]
Python internally converts it to: s.__getitem__(slice(a, b, c))'''
 
s = 'bicycle'
print(s[::3])    # step 3 → bye
print(s[::-1])   # reverse → elcycib
print(s[::-2])   # reverse skipping → eccb

'''You can name slices
Useful in parsing fixed-width text.'''

SKU         = slice(0, 6)
DESCRIPTION = slice(6, 40)
PRICE       = slice(40, 52)

line = "1909  Pimoroni PiBrella  $17.50"

print(line[SKU])
print(line[DESCRIPTION])
print(line[PRICE])

# 3. Multidimensional Slicing

'''Python normally allows only 1D slicing.
But you can receive multiple indexes as a tuple:

a[i, j] -> Python converts this to:

a.__getitem__((i, j))'''

class Matrix:
    def __getitem__(self, index):
        print("Index received:", index)

m = Matrix()
m[2, 3]        # prints (2, 3)

x[1, 2]
x[1:5, 2:4]
x[1, ...]     # ellipsis

# 4. Ellipsis (...)

'''... is a real Python object:
print(Ellipsis)
print(...) 
NumPy uses it for slicing many dimensions:
x[i, ...]  # means x[i, :, :, :]'''

# 5. Assigning to Slices
# You can modify lists using slices directly.

l = list(range(10))
l[2:5] = [20, 30]
print(l)
# [0, 1, 20, 30, 5, 6, 7, 8, 9]

# Delete slice
del l[5:7]
print(l)
# [0, 1, 20, 30, 5, 8, 9]

# Assign to strided slice
l = [0,1,20,30,5,6,7,8,9]
l[3::2] = [11, 22]
print(l)
# [0,1,20,11,5,22,9]

# IMP ❌ Slice assignment must receive an iterable
l[2:5] = 100   # ❌ error
# Correct:
l[2:5] = [100]

# 6. Using + and * with sequences
#  + concatenates, creates new object
a = [1, 2]
b = [3, 4]
c = a + b
print(c)    # [1,2,3,4]
# * repeats sequence
l = [1, 2]
print(l * 3)
# [1, 2, 1, 2, 1, 2]


# 7. Warning: * with nested lists
x = [[3, 6], [2]] * 3
print(x)
# [[3, 6], [2], [3, 6], [2], [3, 6], [2]]


# All 3 inner lists are the same object:

x[0].append(5)
print(x)
# [[3, 6, 5], [2], [3, 6, 5], [2], [3, 6, 5], [2]]   all 0th index list changed!
 
# Correct way:
x = [[] for _ in range(3)]


#---------------------------------------------------------------------------------------------------------
#Building Lists of List

list_of_list = [['_'] * 3 for i in range(3)]
print(list_of_list)

list_of_list[1][2] = 'X'
print(list_of_list)

#---------------------------------------------------------------------------------------------------------
# Augmented Assignment with Sequences

try : 
    t = (1, 2, [30, 40])
    t[2] += [50, 60]
except TypeError as err:
    print(t)
    print(err)

'''What happens next? Choose the best answer:
A. t becomes (1, 2, [30, 40, 50, 60]).
B. TypeError is raised with the message 'tuple' object does not support item
assignment.
C. Neither.
D. Both A and B.

ANS -> D
'''


#---------------------------------------------------------------------------------------------------------
# list.sort Versus the sorted Built-In 

'''
1. list.sort()
Works only on lists
Sorts in place (changes the original list)
Returns None
Faster (no new list created)

2. sorted()
Works on any iterable (list, tuple, dict, set, generator, etc.)
Returns a new sorted list
Does not change the original data
'''

#list.sort() -> return None as it does not create new list
#normal sort
nums = [3, 1, 2]
x = nums.sort()
print(x)   # None
print(nums)  # [1, 2, 3]

#using reverse sort
fruits = ['grape', 'raspberry', 'apple', 'banana']
fruits.sort(reverse=True)
print("Descending:", fruits)

#using key sort
fruits = ['grape', 'raspberry', 'apple', 'banana']
fruits.sort(key=len)
print("Sort by length:", fruits)


#sorted(list) -> return new list + chaining possible onit

#using normal sorted
fruits = ['grape', 'raspberry', 'apple', 'banana']
new_list = sorted(fruits)
print(new_list)  # ['apple', 'banana', 'grape', 'raspberry']
print(fruits)    # ['grape', 'raspberry', 'apple', 'banana']   <-- unchanged

#using reverse sort
fruits = ['grape', 'raspberry', 'apple', 'banana']
print(sorted(fruits, reverse=True))

#using key sort
fruits = ['grape', 'raspberry', 'apple', 'banana']
print(sorted(fruits, key=len))


#---------------------------------------------------------------------------------------------------------
# When a List Is Not the Answer

'''1. Lists are flexible but not efficient for all cases
Can store any type of data.
Easy to use.
BUT: high memory usage and slow in certain operations.
'''

''' 2. Use array when you need memory-efficient numeric storage
Best for millions of numbers (floats/ints).
Stores data in compact C-style format.
Much smaller memory footprint than lists.
Type must be fixed (e.g., all floats).
'''
import array
arr = array.array('f', [1.1, 2.2, 3.3])

'''3. Use deque for fast append/pop from both ends
List operations at the front (insert(0, x) / pop(0)) are slow — O(n).
deque is optimized for:
append()
appendleft()
pop()
popleft()
All in O(1) time.
'''
from collections import deque
dq = deque([1, 2, 3])
dq.appendleft(0)

'''4. Use set for fast membership tests
Checking item in list is O(n) — slow.
Checking item in set is O(1) — very fast.
Sets are good when you frequently test membership.
⚠️ Set limitations:
Unordered (no stabe indexing)
Not a sequence → cannot slice, index, or maintain order.
'''
s = {1, 2, 3}
3 in s  # Fast

''' 5. When should you still use lists?
Use lists when you need:
Ordering of elements.
Indexing (lst[i]).
Slicing (lst[a:b]).
'''