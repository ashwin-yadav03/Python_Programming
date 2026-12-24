def SumDigits(No):
    iSum = 0

    while No > 0:
        iDigit = No % 10
        iSum = iSum + iDigit
        No = No // 10

    return iSum

def main():
    No = int(input("Enter number: "))

    iRet = SumDigits(No)

    print("Sum of digits:", iRet)

if __name__ == "__main__":
    main()