import sys
from functools import partial


def main():
    keys = sys.stdin.readline().strip().split(" ")

    funcs = []

    for key in keys:
        if "oct" in key:
            funcs.append(partial(octal))
        elif "bksp" in key:
            funcs.append(partial(backspace))
        elif "/" in key:
            divisor = int(key[key.index("/") + 1 : key.index("]")])
            funcs.append(partial(divide, n=divisor))
        elif "*" in key:
            multiplier = int(key[key.index("*") + 1 : key.index("]")])
            funcs.append(partial(multiply, n=multiplier))
        elif "->" in key:
            a = int(key[key.index("[") + 1 : key.index("-")])
            b = int(key[key.index(">") + 1 : key.index("]")])
            funcs.append(partial(replace, n=a, m=b))
        else:
            n = int(key[key.index("[") + 1 : key.index("]")])
            funcs.append(partial(append, n=n))

    possible_numbers = set()
    possible_numbers.add(0)

    # doing it iteratively now, keeping a set of all the numbers we have yet to apply the functions to and get their results
    # only add new numbers if they don't already exist in possible numbers, meaning we have already checked them

    working_numbers = set()
    working_numbers.add(0)

    while True:
        print(possible_numbers, working_numbers)
        new_ones = set()

        for value in working_numbers:
            for f in funcs:
                result = f(value)
                if result not in possible_numbers:
                    new_ones.add(result)
                    possible_numbers.add(result)

        if len(new_ones) == 0:
            break
        working_numbers = new_ones.copy()

    print(sum(possible_numbers))


def append(input: int, n: int) -> int:
    result = int(str(input) + str(n))
    # print("append- ", input, result)
    if len(str(result)) > 4:
        return input
    return result


def multiply(input: int, n: int) -> int:
    result = input * n
    # print("multiply- ", input, result)
    if len(str(result)) > 4:
        return input
    return result


def divide(input: int, n: int) -> int:
    result = input // n
    # print("divide- ", input, result)
    if len(str(result)) > 4:
        return input
    return result


def replace(input: int, n: int, m: int) -> int:
    result = int(str(input).replace(str(n), str(m)))
    # print("replace- ", input, result)
    if len(str(result)) > 4:
        return input
    return result


def octal(input: int) -> int:
    result = int(oct(input)[2:])
    # print("octal- ", input, result)
    if len(str(result)) > 4:
        return input
    return result


def backspace(input):
    n = str(input)[:-1]
    try:
        result = int(n)
    except ValueError:
        result = 0

    # print("backspace- ", input, result)
    if len(str(result)) > 4:
        return input
    return result


if __name__ == "__main__":
    main()
