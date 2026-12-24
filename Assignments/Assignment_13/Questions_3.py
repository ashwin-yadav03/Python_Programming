def CheckPerfect(No):
    iSum = 0

    for i in range(1, No):
        if No % i == 0:
            iSum = iSum + i

    if iSum == No:
        return True
    else:
        return False

def main():
    No = int(input("Enter number: "))

    bRet = CheckPerfect(No)

    if bRet == True:
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()