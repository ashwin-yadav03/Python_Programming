Cube = lambda No: No * No * No

def main():
    No = int(input("Enter number: "))

    iRet = Cube(No)

    print("Cube:", iRet)

if __name__ == "__main__":
    main()