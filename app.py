from calculator import add, subtract, multiply


def main():
    a, b = 10, 3
    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")


if __name__ == "__main__":
    main()
