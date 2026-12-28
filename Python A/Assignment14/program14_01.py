Square  = lambda No : No**2

def main():

    Value = int(input("Enter the No Please :"))

    Ans = Square(Value)
    
    print("Square is :",Ans)

if __name__=="__main__":
    main()