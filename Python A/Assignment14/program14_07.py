Div = lambda No:No%5==0


def main():
    Number = int(input("Enter the number please :"))


    Five = Div(Number)
    if(Five):
        print("True")
    else:
        print("False")


if __name__=="__main__":
    main()