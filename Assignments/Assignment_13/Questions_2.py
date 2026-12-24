def Area(radius):
    PI = 3.14
    iArea = PI * radius * radius
    return iArea

def main():
    radius = float(input("Enter radius: "))

    iRet = Area(radius)

    print("Area of circle:", iRet)

if __name__ == "__main__":
    main()