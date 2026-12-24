def Arithmatic(No1, No2):
    Add = No1 + No2

    print("Addition is :",Add )

    Sub = No1 - No2
    
    print("Subtraction is :",Sub )

    Mul = No1 * No2
    
    print("Multiplication is :",Mul )

    Div = No1 / No2
    
    print("Division is :",Div )

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Arithmatic(Value1,Value2)
if __name__ == "__main__":
    main() 