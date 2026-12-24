def CheckPalindrome(No):
    iOriginal = No
    iRev = 0

    while No > 0:
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10

    if iOriginal == iRev:
        return True
    else:
        return False

def main():
    No = int(input("Enter number: "))

    bRet = CheckPalindrome(No)

    if bRet == True:
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()