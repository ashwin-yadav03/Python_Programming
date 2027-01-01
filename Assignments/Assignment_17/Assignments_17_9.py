def CountDigit(No):
    Count = 0

    while(No > 0):
        No = No // 10
        Count = Count + 1

    return Count

def main():
    No = int(input("Enter number: "))

    Ret = CountDigit(No)

    print("Number of digits:", Ret)

if __name__ == "__main__":
    main()