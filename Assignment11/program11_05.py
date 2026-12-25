def Reverse(n):
    Result = ""

    for i in str(n):
        Result = i + Result


    return int(Result)


def main():
    value = int(input("Enter the no please :"))
    
    Oppo = Reverse(value)
    if value==Oppo:
        print("The Given number Is A Palindrome.")
    else:
        print("The Given number Is A Not Palindrome.")
    
    
if __name__=="__main__":
    main()