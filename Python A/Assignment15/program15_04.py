from functools import reduce

Add = lambda A,B :A+B

def main():
    Data = [1,2,3,4,5,6,7,8,9,10,11]

    Rdata = reduce(Add,Data)
    print("Reduced data is :",Rdata)


if __name__=="__main__":
    main()