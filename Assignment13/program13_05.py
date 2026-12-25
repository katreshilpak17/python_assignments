def marks(n):
    if(n>=75):
        print("Distinction")
    elif(n>=60):
        print("First Class")
    elif(n>=50):
        print("Second Class")
    else:
        print("Fail")

def main():
    M = int(input("Enter the Marks"))

    Result = marks(M)

    print("Result is :",Result)


if __name__=="__main__":
        main()