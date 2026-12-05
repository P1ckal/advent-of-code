import sys
from collections import defaultdict


def main():
    nums = map(int, sys.stdin.read().splitlines())

    count = defaultdict(int)
    for num in nums:
        count[num] += 1

    freq = sorted(count.keys(), key=lambda n: count[n], reverse=False)

    print(freq[0] * freq[1] * freq[2])


if __name__ == "__main__":
    main()
