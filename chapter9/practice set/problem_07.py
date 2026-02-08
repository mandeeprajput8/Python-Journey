# Write a program to find out the line number where python is present from ques 6.


with open("log.html", "r") as f:
    lines = f.readlines() # read the content of the log file one line at a time.

lineno = 1 #initialize the line no by 1
for line in lines:
    if ("python" in line):
        print(f"The word 'python' is present in the log file and line no is {lineno}")
        break # the loop will run for all the lines in the log file and then only else statement will run
    # as soon as the loop encounters the word for the first time it will break the loop and finsh the prog.
    lineno+=1 #increment line if "python" word not present in the line
else: # runs if after reading all the lines 'python' is not found
    print("The word 'python' is not there in the log file")