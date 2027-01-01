import Arithmetic

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    print("Addition is:", Arithmetic.Add(No1, No2))
    print("Subtraction is:", Arithmetic.Sub(No1, No2))
    print("Multiplication is:", Arithmetic.Mult(No1, No2))

    if No2 != 0:
        print("Division is:", Arithmetic.Div(No1, No2))
    else:
        print("Division is not possible")

if __name__ == "__main__":
    main()