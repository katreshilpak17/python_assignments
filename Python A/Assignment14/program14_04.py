Min = lambda A,B: A if A<B else B

def main():
    No1 = int(input("Enter the first number :"))

    No2 = int(input("Enter the second number :"))

    Minimum = Min(No1,No2)
    print("Smaller number is :",Minimum)

if __name__=="__main__":
    main()