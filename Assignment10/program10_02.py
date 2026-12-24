def SumNatural(n):
    Result = 0
    Result = n*(n+1)/2
    return Result

def main():
    Number = int(input("Enter the number please:"))

    sum = SumNatural(Number)
    print("Sum of first",Number ,"number is :",sum)


if __name__=="__main__":
    main()