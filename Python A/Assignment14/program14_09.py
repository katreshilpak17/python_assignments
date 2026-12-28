Multiplication = lambda A,B: A*B


def main():
    Value1 = int(input("Enter the first number :"))

    Value2 = int(input("Enter the second number :"))

    Mul = Multiplication(Value1,Value2)
    print("Multiplication is :",Mul)

if __name__=="__main__":
    main()