import math
import sys
from collections import defaultdict


def main():
    # convert input into single-directional connections,
    # hashmap of (number -> set of connections)
    instructions = sys.stdin.read().strip().splitlines()

    # adjacency list
    adj = defaultdict(set)

    for instruction in instructions:
        number, connections = instruction.split("-")
        for connection in map(int, connections.split(",")):
            adj[int(number)].add(connection)

    # other way now
    for number, connections in adj.copy().items():
        for connection in connections:
            adj[connection].add(number)

    size = len(adj)
    side_len = int(math.sqrt(size))

    # start in only one corner and build from there
    start = next(num for num in adj if len(adj[num]) == 2)

    arr = [[0 for _ in range(side_len)] for _ in range(side_len)]

    arr[0][0] = start

    # create first row
    for i in range(side_len - 1):
        num = arr[0][i]
        for n in adj[num]:
            if len(adj[n]) <= 3:
                adj[n].remove(num)
                adj[num].remove(n)
                arr[0][i + 1] = n
                break


    # make columns from rows
    # assumption is that there is only one neighbor left for each num
    for i in range(side_len - 1):
        for j in range(side_len):
            num = arr[i][j]
            n = adj[num].pop()
            adj[n].remove(num)
            arr[i + 1][j] = n
        # prune within the newly created row
        for j in range(side_len):
            num = arr[i + 1][j]
            for n in adj[num].copy():
                if n in arr[i + 1]:
                    adj[n].remove(num)
                    adj[num].remove(n)

    print(arr)

    # now use this to flip/rotate so that coord match
    print(find_in_arr(arr, 1))
    print(find_in_arr(arr, 2))
    print(find_in_arr(arr, 3))
    print(find_in_arr(arr, 2026))

    # The rest of this was not solved with python, see below for solution.
    # https://www.desmos.com/calculator/bdbbmrvxxm


def find_in_arr(arr, n):
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] == n:
                return i, j
    return -1


if __name__ == "__main__":
    main()
