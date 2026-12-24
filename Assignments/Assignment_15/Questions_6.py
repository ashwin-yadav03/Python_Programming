from functools import reduce

def main():
    Data = [10, 25, 5, 40, 15]

    Result = reduce(lambda No1, No2: No1 if No1 < No2 else No2, Data)

    print("Minimum:", Result)

if __name__ == "__main__":
    main()