def CountDigits(No):
    iCount = 0

    while No > 0:
        No = No // 10
        iCount = iCount + 1

    return iCount

def main():
    No = int(input("Enter number: "))

    iRet = CountDigits(No)

    print("Count of digits:", iRet)

if __name__ == "__main__":
    main()