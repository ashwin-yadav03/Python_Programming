def Addition(Arr):
    Sum = 0

    for i in Arr:
        Sum = Sum + i

    return Sum

def main():
    Size = int(input("Enter number of elements: "))

    Arr = []

    print("Enter elements:")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Ret = Addition(Arr)

    print("Addition is:", Ret)

if __name__ == "__main__":
    main()