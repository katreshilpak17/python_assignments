from functools import reduce
Min = lambda A,B :A if A<B else B


def main():
    Data = [24,26,2183,25]
    Radata = reduce(Min,Data)
    print("Reduced data is :",Radata)


if __name__=="__main__":
    main()
