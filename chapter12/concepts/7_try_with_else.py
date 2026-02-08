# we use try with else when we want something to run once try clause has been successfully executed
# block of code that runs when try is successful

try: 
    a = int(input("Enter a number: "))
    print(a)

except Exception as e:
    print(e)

else:
    print("The code has been succesfully executed, try clause was successfull!!")
