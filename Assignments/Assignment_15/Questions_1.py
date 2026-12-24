def main():
    Data = [1, 2, 3, 4, 5]

    Result = list(map(lambda No: No * No, Data))

    print("Squares:", Result)

if __name__ == "__main__":
    main()