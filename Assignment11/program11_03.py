def sum(n):
    Result = 0
    for i in str(n):
        Result = Result+ int(i)
    return Result


def main():
    Value = int(input("Enter the no please :"))

    ADD = sum(Value)
    print("The sum of digits is ",ADD)



if __name__=="__main__":
    main()