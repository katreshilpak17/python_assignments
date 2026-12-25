def Start(n):
    Result = ""
    for i in range(1,n+1):
     Result = Result + str(i)
    return Result
def main():

    Value = int(input("Enter the number please :"))

    order = Start(Value)
    print(order,"order is")


if __name__=="__main__":
    main()