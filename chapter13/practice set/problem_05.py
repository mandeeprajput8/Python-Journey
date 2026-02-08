#  Write a program to find the maximum of the numbers in a list using the reduce 
# function. 

from functools import reduce

l1 = [12,134,213,12,2,-112,65,4,33,34,100]

# the reduce function performs sequential computation
# here the function is comparing two numbers at a time and returning the greater number, so the reduce fucntion here will compare the first two numbers first, return the greater number among them and then compare it to the next number and then again choose greater among them and comapare to the next number and so on 

def greater(a,b):
    if(a>b):
        return a
    return b

s = reduce(greater, l1)
print(s)