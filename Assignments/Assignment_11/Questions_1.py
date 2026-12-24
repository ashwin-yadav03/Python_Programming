def ChkPrime(No):
    if No <= 1:
        print("Not a Prime Number ")
        return

    for iCnt in range(2,No):
        if No % iCnt == 0:
            print("Not a Prime Number")
            return
    print("Prime Number")

def main():
    Value = int(input("Enter a Number : "))

    Value = ChkPrime(Value)


if __name__ == "__main__":
    main()