# Write a program to generate multiplication tables from 2 to 20 and write it to the 
# different files. Place these files in a folder for a 13 – year old.

# we first did the first job using nested for loop of generating multiplication table from 2 to 20

'''this is how you will generate the table from 2 to 20 with a single piece of code.'''
# for j in range(2,21):
#     for i in range(1,11):
#         print(f"{j} x {i} = {j*i}")
#     print("\n")
#     j+=1 # increments value of j by 1 j+=1 --> j=j+1

 

'''NOW we will understand how to add the the table of diff num in different file
and store them in the same folder.

SO as far as the folder part is concecerned we will create it manually
and then using file operation and open that folder in write mode and also mention
the name of the different files to be generated.'''


def generateTable(n): # n ranges between 2 to 20
    table = "" # empty variable in which we will store table for different i
    for i in range(1,11):
        table+= f"{n} X {i}= {n*i}\n" # add this data into the table var
    with open(f"tables/table_of_{n}.txt", "w") as f: #open folder tables and 
        # make txt files for n tables 
        f.write(table) #write the data of table into the .txt files

for i in range(2,21):
    generateTable(i) # here i ranges from 2 to 20 thus n in the function will also range
                     # from 2 to 20 
