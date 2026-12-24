Divisible = lambda No: No % 5 == 0

def main():
    No = int(input("Enter number: "))

    bRet = Divisible(No)

    print(bRet)

if __name__ == "__main__":
    main()