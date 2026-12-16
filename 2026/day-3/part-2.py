import sys


def main():
    # turn text input into 2d array
    map = [list(n) for n in list(sys.stdin.read().strip().splitlines())]

    total = 0
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == "#":
                total += checkForBox(map, i, j)

    print(total)


def checkForBox(map, i, j):
    checkDistRow = len(map) - i
    checkDistCol = len(map[0]) - j

    # i = y = row, j = x = col

    # for where these checks with a and b come from, see here
    # (https://www.desmos.com/calculator/at65lvrttv)
    count = 0
    for a in range(0, checkDistRow):
        for b in range(1, checkDistCol):
            # print(checkDistCol, checkDistRow, i, j, a, b)

            # bounds checking
            if (
                j - a < 0
                or j - a + b < 0
                or i + a + b >= len(map)
                or j - a + b >= len(map[0])
            ):
                continue
            if (
                map[i + a][j + b] == "#"
                and map[i + a + b][j - a + b] == "#"
                and map[i + b][j - a] == "#"
            ):
                # print(checkDistCol, checkDistRow, i, j, a, b)
                count += 1

    return count


if __name__ == "__main__":
    main()
