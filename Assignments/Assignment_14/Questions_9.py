Multiplication = lambda No1, No2: No1 * No2

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    iRet = Multiplication(No1, No2)

    print("Multiplication:", iRet)

if __name__ == "__main__":
    main()