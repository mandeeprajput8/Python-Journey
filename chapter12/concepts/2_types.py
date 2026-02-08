a : int = 2 # syntax is , variable ':' datatype = value

b : str = "Mandeep"

def sum(a:int, b:int) -> int: # def funcName(input typehints)->o/p datatype
    return a+b

print(sum(23,7))

# type hints helps you or other users when u work on each others codes, knowing exactly what a function or a variable does.


from typing import List, Tuple, Dict, Union

# List of integers 
numbers: List[int] = [1, 2, 3, 4, 5] 
# Tuple of a string and an integer 
person: Tuple[str, int] = ("Alice", 30) # tuple of 2 values, a string and an integer
# Dictionary with string keys and integer values 
scores: Dict[str, int] = {"Alice": 90, "Bob": 85} # dict of key str and value int
# Union type for variables that can hold multiple types 
identifier: Union[int, str] = "ID123" # either int or str, both can be there or even one of them can be there.
identifier = 12345  # Also valid 

# These annotations help in making the code self-documenting and allow developers to 
# understand the data structures used at a glance. 