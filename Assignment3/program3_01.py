#User defined function is a function that is defined or created by the User or 
#programmer
def Multiplication(No1,No2):
    Result = 0
    Result = No1*No2
    return Result

def main():

    Value1  = int(input("Enter the first No:"))
    Value2 = int(input("Enter the second No:"))

    Ans = Multiplication(Value1,Value2)
    print("Multiplication is:",Ans)









if __name__=="__main__":
    main()



