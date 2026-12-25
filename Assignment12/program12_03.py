def Addition(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result

def Substraction(No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def Multiplication(No1,No2):
    Result = 0
    Result = No1* No2
    return Result

def Division(No1,No2):
    Result = 0
    Result = No1/ No2
    return Result

def main():
    value1 = int(input("Enter the first No :"))

    value2 = int(input("Enter the second No :"))

    Add = Addition(value1,value2)
    print("Addition of the number is :",Add)

    Sub = Substraction(value1,value2)
    print("Sunstraction of the number is :",Sub)
    Mul = Multiplication(value1,value2)
    print("Multiplication of the number is :",Mul)
    Div = Division(value1,value2)
    print("Division of the number is :",Div)


if __name__=="__main__":
    main()