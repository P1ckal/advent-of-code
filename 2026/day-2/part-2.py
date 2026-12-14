import sys
from collections import defaultdict


def main():
    pattern = "roygbv"
    program = sys.stdin.read().strip()
    # starts at r

    # create dict of chars and how many there are.
    # re-set up program based on those amounts and optimal placement
    # run length calculator

    count = defaultdict(int)
    for char in program:
        count[char] += 1


    with open("out.txt", "w", encoding="utf-8") as f:
        for i in range(0, -6, -1):
            char = pattern[i]
            if char in count:
                f.write(char * count[char])


if __name__ == "__main__":
    main()
