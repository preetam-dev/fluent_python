# Dict Comprehensions

'''A concise way to build dictionaries from any iterable, similar to list comprehensions.
Syntax:
{ key: value  for item in iterable  if condition }
'''

# List of tuples: (dialing_code, country_name)
dial_codes = [
    (880, 'Bangladesh'),
    (55,  'Brazil'),
    (86,  'China'),
    (91,  'India'),
    (62,  'Indonesia'),
    (81,  'Japan'),
    (234, 'Nigeria'),
    (92,  'Pakistan'),
    (7,   'Russia'),
    (1,   'United States'),
]

# -----------------------------------------
# Example 1: Build dictionary {country: code}
# -----------------------------------------
country_dial = {country: code for code, country in dial_codes}

print("Country to Dial Code:")
print(country_dial)
print()


# -----------------------------------------
# Example 2: Filter + reverse + transform
# Condition: pick only codes < 70
# Build dict {code: COUNTRY_NAME_UPPER}
# -----------------------------------------

filtered_codes = {
    code: country.upper()
    for country, code in sorted(country_dial.items())
    if code < 70
}

print("Filtered & Transformed:")
print(filtered_codes)
print()


# -----------------------------------------
# Example 3: Basic loop version (to compare)
# -----------------------------------------
loop_version = {}
for code, country in dial_codes:
    loop_version[country] = code

print("Loop Version (same as Example 1):")
print(loop_version)


# -----------------------------------------
# Map Unpacking
# -----------------------------------------
def dump(**kwargs):
    return kwargs

result = dump(**{'x': 1}, y=2, **{'z': 3}, a=9)
#Duplicate keys NOT allowed in function calls
print(result)

# ** inside a dictionary literal -> here x will get the override with latest vakue
d = {'a': 0, **{'x': 1}, 'y': 2, **{'z': 3, 'x': 4}}
print(d)



# Merging Mappings with |
d1 = {'a' : 1, 'b' : 2}
d2 = {'c' : 3, 'd' : 4}

print(d1 | d2)
print(d1)
print(d2)

#Pattern Matching with Mappings
def get_creators(record: dict) -> list:
    match record:
        case {'type': 'book', 'api': 2, 'authors': [*names]}:  
            return names
        case {'type': 'book', 'api': 1, 'author': name}:  
            return [name]
        case {'type': 'book'}:  
            raise ValueError(f"Invalid 'book' record: {record!r}")
        case {'type': 'movie', 'director': name}:  
            return [name]
        case _:  
            raise ValueError(f'Invalid record: {record!r}')

d1 = {'type':'book', 'api':2, 'author':'preetam'} 
print(get_creators(d1))


# Standard API of Mapping Types
from collections import abc
my_dict = {}
print(isinstance(my_dict, abc.Mapping))
print(isinstance(my_dict, abc.MutableMapping))


# What Is Hashable
# enumerator func -> __hash__() it return true if onlu object hash doesn't change during its lifetime
#two compare two object we use __eq__() if these return true then hash calue for these two objcet must be same
