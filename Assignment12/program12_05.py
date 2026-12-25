def Start(n):
    Result = ""
    for i in range(1,n+1):
     Result =  str(i) + Result
    return Result
def main():

    Value = int(input("Enter the number please :"))

    order = Start(Value)
    print(order," Reverse order is")


if __name__=="__main__":
    main()