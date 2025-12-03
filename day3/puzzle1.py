import numpy as np


def main():
    with open("day3/input.txt", "r") as file:
        lines = file.read().splitlines()

    total = 0

    # parse each line into an array
    for line in lines:
        print(line)
        # line = np.array(list(line)) this gives array of characters
        line = np.fromiter(line, dtype=int)

        # find the index of the largest value (leftmost if tie)
        index = np.argmax(line[:-1])

        first_digit = line[index]

        # find the largest value between index and rightmost
        second_digit = np.max(line[index + 1 :])

        num = first_digit * 10 + second_digit

        total += num
        print(num)

    print(total)


if __name__ == "__main__":
    main()

# 17314 is too high
