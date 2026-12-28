Count = lambda A :(A%2==0)


def main():
    DATA = [1,2,3,4,5,6,7,8,9,10]

    Fdata = list(filter(Count,DATA))
    print(" Count of Filtered data is :",len(Fdata))


if __name__=="__main__":
    main()