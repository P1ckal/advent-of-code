import sys
from functools import partial
from itertools import product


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

    # now we have list of funcs to brute force over for possible numbers with 3 applications

    press_combos = []
    for i in range(3 + 1):
        press_combos += list(product(funcs, repeat=i))

    possible_numbers = []
    for comb in press_combos:
        value = 0
        for f in comb:
            value = f(value)
        print(value)
        possible_numbers.append(value)

    print(sum(possible_numbers))
    print(sum(set(possible_numbers)))


def append(input: int, n: int) -> int:
    print("append- ", input, n)
    return int(str(input) + str(n))


def multiply(input: int, n: int) -> int:
    print("multiply- ", input, n)
    return input * n


def divide(input: int, n: int) -> int:
    print("divide- ", input, n)
    return input // n


def replace(input: int, n: int, m: int) -> int:
    print("replace- ", input, n, m)
    return int(str(input).replace(str(n), str(m)))


def octal(input: int) -> int:
    print("octal- ", input)
    return int(oct(input)[2:])


def backspace(input):
    print("backspace- ", input)
    n = str(input)[:-1]
    try:
        return int(n)
    except ValueError:
        return 0


if __name__ == "__main__":
    main()
