'''
ALWAYS COMEBACK TO THIS PARTICULAR EXAMPLE WHENEVER YOU WANT TO REVISE
THE CONCEPT OF RECURSION
factorial(0)= 1
factorial(1)= 1
factorial(2)= 2 X 1
factorial(3)= 3 X 2 X 1
factorial(4)= 4 X 3 X 2 X 1
factorial(5)= 5 X 4 X 3 X 2 X 1

factorial(n) = n X (n-1) X .... X 3 X 2 X 1
is same as :
factorial(n) = n * factorial(n-1)
here factorial(n-1) = (n-1) X (n-2) X 3 X 2 X 1
'''

def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)

n = int(input("Enter a Number: "))
print(f"The factorial for the number is: {factorial(n)}")

