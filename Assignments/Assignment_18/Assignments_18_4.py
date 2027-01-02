def Frequency(Arr, No):
    Count = 0

    for i in Arr:
        if(i == No):
            Count = Count + 1

    return Count

def main():
    Size = int(input("Enter number of elements: "))

    Arr = []

    print("Enter elements:")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Search = int(input("Enter element to search: "))

    Ret = Frequency(Arr, Search)

    print("Frequency is:", Ret)

if __name__ == "__main__":
    main()