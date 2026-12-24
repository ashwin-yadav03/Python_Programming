def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8]

    Result = len(list(filter(lambda No: No % 2 == 0, Data)))

    print("Count of even numbers:", Result)

if __name__ == "__main__":
    main()