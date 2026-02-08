# the finally clause runs irrespective of whether the try is successful or except is successful, even if the try is unsuccsessfull and the except is commented out, the finally block will run and then the program will crash 

def main():
    try: 
        a = int(input("Enter a number: "))
        print(a)
        return #when return is true, meaning the above code works, then the rest of the code doesnt run

    except Exception as e:
        print(e)
        return

    # but when we use finally, even if try or except is succesfull, finally humesha chlega hi chlega
    finally:
        print("This is the finally clause.")

main()