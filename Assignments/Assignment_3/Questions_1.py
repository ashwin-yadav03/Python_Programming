def Multiplication(No1 , No2):
    Result = 0
    Result = No1 * No2
    return Resultimport sys

def DisplayInfo(Value):
    print("Data Type:", type(Value))
    print("Memory Address:", id(Value))
    print("Size in Bytes:", sys.getsizeof(Value))

def main():
    Value = input("Enter a value: ")

    DisplayInfo(Value)

if __name__ == "__main__":
    main()

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    iRet = Multiplication(Value1,Value2)

    print("Multiplication is : ",iRet)

if __name__ == "__main__":
    main()