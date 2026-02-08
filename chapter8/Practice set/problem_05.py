# 5. Write a python function to print first n lines of the following pattern: 
# *** 
# **               
# * - for n = 3

# ALWAYS REMEMBER THE SOLUTUION FOR STAR PATTERN QUESTIONS ARE ALWAYS FOUND BY HIT & TRIAL.
print("Using loops: ")
def pattern():
    n = int(input("\nEnter number for the pattern: "))
    #usual order that we see
    '''
    *
    **
    ***
    '''
    for i in range(1,n+1):
        print("*" * i)
    print("\n")
    # the reverse of the first pattern 
    '''
    ***
    **
    *
    '''

    for i in range(0,n): #here we will use the range from 0 to n-1
        print("*" * (n-i)) 
    
# ranges in each of these for loops have to decided very carefully as they can alter the output
pattern()

'''
Dry run of code of PROBLEM 05:-->

Here for the dry run we are taking n=3
loop runs from 0 to (n-1) that is 0 to 2, 3 times
for i = 0
print '*' (n-i) times that is for 3 - 0 = 3 stars
then for i = 1
print '*' for (n - 1) time that is 2 stars
and finally print '*' for (n - 2) times that is 1 star
'''
print("\nUsing recursive call")
# solving the above problem using recursion
def patt(n):
    if (n==0):
        return 
    print("*" * n) # print the star pattern for n times, toh phele 3 baar print hojayega
    patt(n-1) # then calling the function recursively to print (n-1) stars JB TK n==0 NA HOJAYE,
              # JAISE HI n==0 THEN return, MEANING STOP THE RECURSION.
patt(7)