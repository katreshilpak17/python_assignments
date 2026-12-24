def Cube(No):
    return No*No*No

def main():

    Value = int(input("Enter the number please :"))

    Ans = Cube(Value)
    print("Cube of the given number is: ",Ans)
if __name__=="__main__":
    main()