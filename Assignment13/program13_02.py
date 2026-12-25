def Circle(r,pi=3.14):
    Result = 0
    Result = pi*r*r
    return Result

def main():
    Radius = int(input("Enter the radius "))
    

    Area = Circle(Radius)

    print("Area of circle is:",Area)

if __name__=="__main__":
    main()


