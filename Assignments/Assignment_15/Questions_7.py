def main():
    Data = ["Python", "Java", "Programming", "C", "Marvellous"]

    Result = list(filter(lambda Name: len(Name) > 5, Data))

    print("Strings:", Result)

if __name__ == "__main__":
    main()