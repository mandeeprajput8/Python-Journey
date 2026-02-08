from functools import reduce

# map example

l1 = [1,2,3,4,5,6,7,8,9,10]

square = lambda n: n*n  # lambda function used

# map(function_name, the data that u want the function to be applied on)
sqList = map(square, l1) 
print(list(sqList)) # we have to convert the sqList to a readable format thus we converted it into a list

# filter example

def even(n):
    if (n%2==0):
        return True
    return False

onlyEven = filter(even, l1) # syntax for filter: filter(function_name, input_list)

print(list(onlyEven)) 
# we can also combine the command like print(list(filter(function_name,input_list)))

# reduce example

def sum(a,b):
    return a+b
def mul(a,b):
    return a*b

print(reduce(sum,l1)) 
# syntax for reduce: reduce(function_name, input_item) 
print(reduce(mul,l1)) 