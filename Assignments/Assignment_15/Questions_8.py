def main():
    Data = [10, 15, 20, 30, 35, 45, 50, 60]

    Result = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Data))

    print("Numbers:", Result)

if __name__ == "__main__":
    main()