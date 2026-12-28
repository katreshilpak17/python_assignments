Checkeven = lambda No: No%2==0 

def main():
    Value = int(input("Enter the number please :"))

    Ans = Checkeven(Value)
    if(Ans):
        print("True")
    else:
        print("False")



if __name__=="__main__":
    main()