import sys
from collections import defaultdict


def main():
    barcodes = sys.stdin.read().strip().splitlines()

    total_instructions = 0

    for barcode in barcodes:
        instructions = defaultdict(lambda: True)
        instructions[1] = True
        instructions[len(barcode)] = True
        # for each char, determine lowest step count so there's no collisions, then take max of that
        # for char at i, step by n
        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue

            for n in range(1, len(barcode)):
                step_invalid = False
                for j in range(i, len(barcode), n):
                    if barcode[j] not in (barcode[i], "?"):
                        # print(barcode[j])
                        step_invalid = True
                        break

                print(i, barcode, n, not step_invalid)
                if step_invalid:
                    instructions[n] = False
                else:
                    instructions[n] = True and instructions[n]

        min_instructions = min([k for k, v in instructions.items() if v])
        print(barcode, min_instructions)
        print()
        total_instructions += min_instructions

    print(total_instructions)


if __name__ == "__main__":
    main()
