Square = lambda A :A**2


def main():
    Data = [1,2,3,4,5,6,7,8,9,10]

    Mdata = list(map(Square,Data))
    print("The squared data is :",Mdata)



if __name__=="__main__":
    main()