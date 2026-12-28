Max = lambda A,B: A if A>B else B   #we can also use if-else for one line statements also
def main():

    Value1 = int(input("Enter the first number :"))

    Value2 = int(input("Enter the second number :"))

    Ans = Max(Value1,Value2)
    print("The greater number is :",Ans)

if __name__=="__main__":
    main()