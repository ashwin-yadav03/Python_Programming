import sys

def DisplayInfo(Value):
    print("Data Type:", type(Value))
    print("Memory Address:", id(Value))
    print("Size in Bytes:", sys.getsizeof(Value))

def main():
    Value = input("Enter a value: ")

    DisplayInfo(Value)

if __name__ == "__main__":
    main()