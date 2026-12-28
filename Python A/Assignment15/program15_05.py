from functools import reduce

Max = lambda A,B : A if A>B else B

def main():
    Data = [1,2,3,13,15,21,23,12]

    Rdata = reduce(Max,Data)
    print("Reduced data is :",Rdata)


if __name__=="__main__":
    main()