import sys


def main():
    map = [list(n) for n in list(sys.stdin.read().strip().splitlines())]

    total = 0
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == "#":
                total += checkForBox(map, i, j)

    print(total)


def checkForBox(map, i, j):
    checkDist = min(len(map) - i, len(map[0]) - j)

    count = 0
    for k in range(1, checkDist):
        if map[i][j + k] == "#" and map[i + k][j] == "#" and map[i + k][j + k] == "#":
            # print(checkDist, i, j, k)
            count += 1

    return count


if __name__ == "__main__":
    main()
