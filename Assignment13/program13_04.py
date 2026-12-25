def Binary(n):
    while n > 0:
        result = n%2
        print(result)
        n = n//2
def main():
    num = int(input("Enter the number please"))

    Bin = Binary(num)

if __name__=="__main__":
    main()