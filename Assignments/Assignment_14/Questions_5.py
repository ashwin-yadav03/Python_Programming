Even = lambda No: No % 2 == 0

def main():
    No = int(input("Enter number: "))

    bRet = Even(No)

    print(bRet)

if __name__ == "__main__":
    main()