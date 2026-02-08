# Write a program to open three files 1.txt, 2.txt and 3.txt if any these files are not 
# present, a message without exiting the program must be printed prompting the same. 
"""
NOTE
for maintaining the folder properly I'm not adding the said file, but you can always create them to test the try clause
So when you run the code only the except block and the finally block will run"""
try:
    with open("1.txt") as f1:
        print(f1.read())

except Exception as e:
    print(e) # here the variable e prints the error that has occured 

try:
    with open("2.txt") as f2:
        print(f1.read())

except Exception as e:
    print(e)

try:
    with open("3.txt") as f3:
        print(f1.read())

except Exception as e:
    print(e)

finally:
    print("The program has been executed successfully")

        



# another way to solve it is this, but here we are observing the concept of FileNotFoundError and using multiple context manager at a time

# try: 
#     with(
#         open("1.txt")as f1,
#         open("2.txt")as f2,
#         open("3.txt")as f3
#     ):
#         f1.read() 
#         f2.read()
#         f3.read()

# # FileNotFoundError is an exception which is raised when a file is not found in the directory or the system, thus the file not found error  

# except FileNotFoundError as e:
#     print(f"\nFile not found error has occured.\n")
#     print(f"Missing file(s): {e.filename}") # e variable calls the filename that is missing

# # if the try clause executes successfully this block will run
# else:
#     print("The file has been read successfully!!!")

# # the finally clause will run irrespective of any outcome
# finally:
#     print("\nThank you for running the code.\n")
