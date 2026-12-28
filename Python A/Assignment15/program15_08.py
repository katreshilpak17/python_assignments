Div = lambda A : A%3==0 and A%5==0


def main():

    Data = [5,10,15,20,35,40,45,50]

    Fdata = list(filter(Div,Data))
    print("Filtered data is :",Fdata)


if __name__=="__main__":
    main()