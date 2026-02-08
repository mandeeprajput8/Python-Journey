# Write a program to mine a log file and find out whether it contains ‘python’. 

with open("log.html", "r") as f:
    content = f.read()

if ("python" in content):
    print("The word 'python' is there in the log file")
else:
    print("The word 'python' is not there in the log file")