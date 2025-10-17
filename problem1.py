theVal=input("enter a value:")
if(theVal.isdigit()):
    print("it is a digit")
elif(theVal.isalpha()):
    print("it is an alphabet")
elif(not theVal.isalnum()):
    print("it is a special character")
else:
    print("it is invalid input")
    