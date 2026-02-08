# The game() function in a program lets a user play a game and returns the score 
# as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or 
# contains the previous Hi-score. You need to write a program to update the Hi
# score whenever the game() function breaks the Hi-score. 

import random

def game():
    print("We are now starting the game...")
    score= random.randint(1,70) #randomly generates a score
    
    #fetch the hiscore 
    with open("hi-score.txt") as f: #opens the hiscore file in read mode
        hiscore = f.read() #read the file and fetches the current score in it using 
        if(hiscore!=""): # if the file is not empty 
            hiscore = int(hiscore) # this score is converted to int (bcoz f.read() func reads the data as a str) and considered the initial hi score
        else:
            hiscore=0 # otherwise if the file is empty the hiscore is initialized to 0

    print(f"Your score is: {score}")

    if(score>hiscore):
        #write this hiscore in the file 
        with open("hi-score.txt", "w") as f:
            hiscore= f.write(str(score)) # write mode only supports str and not int type     
    return score

game()




