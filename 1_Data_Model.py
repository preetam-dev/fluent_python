
'''
Example1.1 Simple way to create class
Two way of creating class
1. Using class keyword
2. Using namedtuple

✅ Use namedtuple when:
1. You only need a simple data container (no methods)

If all you need is to store data with names, like:
Card (rank, suit)
Point (x, y)
Color (r, g, b)
User(id, name)

Then namedtuple is perfect.
Example:
Point = namedtuple("Point", ["x", "y"])
p = Point(10, 20)

Fast, readable, minimal.

2. The data should be immutable
namedtuple objects behave like tuples — they cannot be modified.
c = Card("A", "Hearts")
c.rank = "K"  # ❌ Error

This is good for data that should not change.

Examples:
configuration data
coordinates
cards
records

3. You want performance
namedtuple is faster and uses less memory than a normal class or dataclass.
For large datasets, it’s ideal.

4. You want a quick, concise structure
If writing a full class feels too heavy:
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

vs

Card = namedtuple("Card", ["rank", "suit"])
Use namedtuple to save time.

❌ When NOT to use namedtuple

Use a normal class (or dataclass) when:

1. You need methods
If your class needs behavior:
class BankAccount:
    def deposit(self): ...
    def withdraw(self): ...
Use a normal class or @dataclass.

2. You need mutability
If values should change:
user.name = "New Name"

Use:
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int

3. You need inheritance or complex logic
namedtuple is not designed for inheritance-heavy designs.

'''
#  Code 
import collections

Card = collections.namedtuple('Card', ['rank', 'suit'])

c1 = Card('A', 'Hearts')
c2 = Card('10', 'Spades')


class FrenchDeck:
    ranks = [str(n) for n in range(2, 11)] + list('JQKA')
    suits = 'spades diamonds clubs hearts'.split()

    def __init__(self):
        self._card = [Card(rank, suit) for suit in self.suits 
                                       for rank in self.ranks]
        
    def __len__(self): 
        return len(self._card)
    
    def __getItem__(self, position):
        return self._card[position]
    
frenchCard = FrenchDeck()
# for card in frenchCard._card :
#     print(card)


#len of deck
print("Len of frenchCards : ", len(frenchCard))
print("Len of frenchCards : ", FrenchDeck.ranks)

print("Len of frenchCards : ", frenchCard.suits)


#first and last card of deck
print(f"first -> {frenchCard._card[0]}  and last -> {frenchCard._card[-1]} of deck")

#pick a random card form deck
from random import choice
random_card = choice(frenchCard._card)
print(f"Random card of the deck -> {random_card} ")


#concept of slicing
print(f"All card b/w 10 to 14 -> {frenchCard._card[9:13]}")

#2. sortign of card
#below function assign the score to each card
# spades > hearts > diamonds > clubs 
# A > K > Q > J > 10 > ... 2
print()
print()
suits_value = dict(spades = 3, hearts=2, diamonds=1, clubs=0)
def  score_card(card):
    rank_index = FrenchDeck.ranks.index(card.rank)
    return rank_index * len(suits_value) + suits_value[card.suit]

for card in sorted(frenchCard._card, key= lambda card : score_card(card)) : 
    print(card)


#3. Emutating Numeric Type

#Example 2 Vector -> apply operation liek +, *, /, -

import math

class Vector :
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Vector(x, y)
    
    def __multi__(self, other):
        x = self.x * other.x
        y = self.y * other.y
        return Vector(x, y)
    
    def __abs__(self):
        return math.hypot(self.x, self.y)
    
    def __bool__(self):
        return bool(abs(self))
    

        
#4. String Representation

# __repr__ and __str__

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person(name={self.name!r}, age={self.age!r})"

    def __str__(self):
        return f"{self.name} is {self.age} years old"

person = Person("Preetam", 27)

print(repr(person)) # manully call repr method here else withou this str is called.



# 5. Boolean Value of a Custom Type
'''
To determine whether a value x is truthy or falsy, Python applies bool(x), which
returns either True or False.

How  bool(x) work -> By default, instances of user-defined classes are considered truthy, unless either
__bool__ or __len__ is implemented. Basically, bool(x) calls x.__bool__() and uses
the result. If __bool__ is not implemented, Python tries to invoke x.__len__(), and
if that returns zero, bool returns False. Otherwise bool returns True.

'''
# A faster implementation of Vector.__bool__ is this:
def __bool__(self):
    return bool(self.x or self.y)


#6. Collection API

'''
Table 1-1. Special method names (operators excluded)

#Category Method names
String/bytes representation ->  __repr__ __str__ __format__ __bytes__ __fspath__

Conversion to number ->  __bool__ __complex__ __int__ __float__ __hash__
__index__

Emulating collections ->  __len__ __getitem__ __setitem__ __delitem__
__contains__

Iteration ->  __iter__ __aiter__ __next__ __anext__ __reversed__

Callable or coroutine execution ->  __call__ __await__

Context management __enter__ __exit__ __aexit__ __aenter__

Instance creation and destruction ->  __new__ __init__ __del__

Attribute management ->  __getattr__ __getattribute__ __setattr__ __delattr__
__dir__
Attribute descriptors ->  __get__ __set__ __delete__ __set_name__

Abstract base classes ->  __instancecheck__ __subclasscheck__

Class metaprogramming ->  __prepare__ __init_subclass__ __class_getitem__
__mro_entries__

'''

'''
Table 1-2. Special method names and symbols for operators

Operator category Symbols Method names

Unary numeric->  - + abs()                  __neg__ __pos__ __abs__

Rich comparison->  < <= == != > >=         __lt__ __le__ __eq__ __ne__ __gt__ __ge__

Arithmetic ->  + - * / // % @ divmod() round() ** pow()        __add__ __sub__ __mul__ __truediv__
__floordiv__ __mod__ __matmul__ __divmod__ __round__ __pow__

Reversed arithmetic (arithmetic operators with swapped
operands)
__radd__ __rsub__ __rmul__ __rtrue
div__ __rfloordiv__ __rmod__ __rmat
mul__ __rdivmod__ __rpow__

Augmented assignment arithmetic-> += -= *= /= //= %= @= **=                __iadd__ __isub__ __imul__ __itrue
                                                                           div__ __ifloordiv__ __imod__ __imat  mul__ __ipow__

                                                                           
Bitwise ->         & | ^ << >> ~              __and__ __or__ __xor__ __lshift__ __rshift__ __invert__

Reversed bitwise -> (bitwise operators with swapped operands)      __rand__ __ror__ __rxor__ __rlshift__ __rrshift__

'''