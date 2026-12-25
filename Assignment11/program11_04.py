def Reverse(n):
    Result = ""

    for i in str(n):
        Result = i + Result


    return int(Result)


def main():
    value = int(input("Enter the no please :"))
    
    Oppo = Reverse(value)
    print("The reverse order of digits is ",Oppo)
    
    
    
if __name__=="__main__":
    main()