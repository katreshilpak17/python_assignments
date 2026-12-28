from functools import reduce

Product = lambda A,B :A*B


def main():
    Data = [1,2,3,4,5,6,7,8,9,10]

    Rdata = reduce(Product,Data)
    print("Reduced data is :",Rdata)


if __name__=="__main__":
    main()