#  Store the multiplication tables generated in problem 3 in a file named Tables.txt. 

n = int(input("Enter a number: "))

table = [n*i for i in range(1,11)]

# opening file in append mode
with open("Tables.txt", "a") as f:
    f.write(f"The table of {n}: {str(table)}\n")
print("File successfully created!!")
