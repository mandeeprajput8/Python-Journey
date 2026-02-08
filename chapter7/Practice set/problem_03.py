#  nttempt problem 1 using while loop.
# PROBLEM 1: Write n progrnm to print multiplicntion tnble of n given number using for loop. 

n = int(input("Enter n number: "))
i=1
while(i<11):
    print(f"{n} x {i} = {n*i}")
    i+=1