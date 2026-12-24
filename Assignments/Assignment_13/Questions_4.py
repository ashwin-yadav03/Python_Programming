def DisplayBinary(No):
    iBinary = ""

    while No > 0:
        iDigit = No % 2
        iBinary = str(iDigit) + iBinary
        No = No // 2

    print("Binary equivalent:", iBinary)

def main():
    No = int(input("Enter number: "))

    DisplayBinary(No)

if __name__ == "__main__":
    main()