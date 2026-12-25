def Rectangle(l,b):
    Result = 0
    Result = l*b
    return Result

def main():
    Length = int(input("Enter the length"))
    Breadth = int(input("Enter the breadth"))

    Area = Rectangle(Length,Breadth)

    print("Area of Rectangle is:",Area)

if __name__=="__main__":
    main()


