Addition = lambda A,B: A+B


def main():
    Value1 = int(input("Enter the first number :"))

    Value2 =int(input("Enter the second number :"))

    Add = Addition(Value2,Value1)
    print("The addition of the two numbers is :",Add)



if __name__=="__main__":
    main()