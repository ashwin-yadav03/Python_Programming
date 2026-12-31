def DisplayLength(Name):
    return len(Name)

def main():
    print("Enter a String : ")
    Name = input()

    Result = DisplayLength(Name)

    print("Length of String is : ",Result)

if __name__ == "__main__":
    main()