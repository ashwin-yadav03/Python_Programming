def Reverse(No):
    iRev = 0

    while No > 0:
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10

    return iRev

def main():
    No = int(input("Enter number: "))

    iRet = Reverse(No)

    print("Reverse number:", iRet)

if __name__ == "__main__":
    main()