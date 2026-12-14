import sys


def main():
    pattern = "roygbv"
    program = sys.stdin.read().strip()


    totalDist = 0
    currentIndex = 0
    for char in program:
        # print(char)
        nextIndex = pattern.index(char)
        if nextIndex > currentIndex:
            totalDist += nextIndex - currentIndex
        else:
            totalDist += nextIndex + (pattern.__len__() - currentIndex)

        currentIndex = nextIndex

    print(totalDist)
            




if __name__ == "__main__":
    main()
