# exception handling aims to continuos execution of code even when minor errors has occured. It basically has two main things, the try clause and the except clause, which handles error that occurs during execution of code efficiently and cleanly.
# it ensures that the program doesnt crash and executes in a safe manner
# try clause/statement holds that part of the code that may lead to an error or an exception
# the except clause/statement contains the code that handles the exception 

try: # if the input is correct and matches the intended datatype then it will get printedand try clause will be executed correctly and the program will run for other functions
    a = int(input("Enter a number: "))
    print(a)

except ValueError as v:
    print(v)

# if the try block fails and the datatype doesnt match the input then it will come to the except block
except Exception as e:
    print(e)

print("Thank you!")

