import math


def check_number(number):
    if number > 7:
        return "Hello"
    return None


def check_name(name):
    if name == "John":
        return "Hello, John"
    return "There is no such name"


def find_multiples(numbers):
    return [number for number in numbers if number % 3 == 0]


def main():
    # 1. check if the number is greater than 7
    while True:
        try:
            number = float(input("Enter a number: "))
            if not math.isfinite(number):
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid number.")

    result = check_number(number)
    if result is not None:
        print(result)

    # 2. check if the name matches John
    name = input("Enter a name: ")
    print(check_name(name))

    # 3. find all numbers divisible by 3
    while True:
        try:
            numbers = list(map(int, input(
                "Enter integers separated by spaces: "
            ).split()))
            print("Multiples of 3:", find_multiples(numbers))
            break
        except ValueError:
            print("Please enter valid integers.")


if __name__ == "__main__":
    main()
