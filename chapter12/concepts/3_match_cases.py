# the match case is used to check the value of a variable against certain cases

def http_protocols(status):
    match status: #will match the value passed in the 'status' variable with the following cases
        case 200: # case 'write the value of the variable here'
            return "OK"
        case 404: 
            return "Not Found" 
        case 500: 
            return "Internal Server Error" 
        case _: 
            return "Unknown status" 
        
print(http_protocols((200)))
print(http_protocols((404)))
print(http_protocols((500)))
print(http_protocols((403)))