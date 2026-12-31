import sys
from collections import defaultdict, deque


def main():
    # convert input into single-directional connections,
    # hashmap of (number -> set of connections)
    instructions = sys.stdin.read().strip().splitlines()

    # adjacency list
    adj = defaultdict(set)

    for instruction in instructions:
        number, connections = instruction.split("-")
        for connection in connections.split(","):
            adj[number].add(connection)

    # other way now
    for number, connections in adj.copy().items():
        for connection in connections:
            adj[connection].add(number)

    # for main loop, look for which nodes have 2 neighbors and add to queue,
    # then check (and prune from) surrounding ones (adj[num]) for if they now only have 2 neighbors.
    dq = deque([num for num in adj if len(adj[num]) == 2])

    while len(dq) > 1:
        num = dq.pop()
        for n in adj[num]:
            adj[n].remove(num)
            if len(adj[n]) == 2:
                dq.appendleft(n)

    print(dq)


if __name__ == "__main__":
    main()
