def Area(length, width):
    iArea = length * width
    return iArea

def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    iRet = Area(length, width)

    print("Area of rectangle:", iRet)

if __name__ == "__main__":
    main()