Checkeven = lambda A:A%2==0


def main():
    Data = [1,2,3,4,5,6,7,8,9,10]

    Fdata = list(filter(Checkeven,Data))
    print("Filtered data is :",Fdata)


if __name__=="__main__":
    main()