Check = lambda A,B,C: A if A>B and A>C else(B if B>C else C) #can we say this nested if 

def main():

    Value1 = int(input("Enter the first number :"))

    Value2 = int(input("Enter the second number :"))

    Value3 = int(input("Enter the third number :"))

    Ans = Check(Value1,Value2,Value3)
    print("Greater number amongst these three is :",Ans)



if __name__=="__main__":
    main()

