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
        num = assemble_biggest(line, 12)
        print(num)
        total += num

        # # find the index of the largest value (leftmost if tie)
        # # cannot be last value
        # index = np.argmax(line[:-1])

        # first_digit = line[index]

        # # find the largest value between index and rightmost
        # second_digit = np.max(line[index + 1 :])

        # num = first_digit * 10 + second_digit

        # total += num
        # print(num)

    print(total)


def assemble_biggest(arr: np.ndarray, n: int) -> int:
    digits = np.zeros(n, dtype=int)
    leftmost = 0
    num = 0
    for i in range(n):
        # search between leftmost and len(digits) - (n-i-1) for the largest value
        # when i=0, rightmost = len(digits) - (n-1) = len(digits) - n + 1
        # when i=n-1, rightmost = len(digits) - (n-n+1-1) = len(digits)
        rightmost = arr.size - (n - i - 1)
        index = np.argmax(arr[leftmost:rightmost])
        digits[i] = arr[leftmost:rightmost][index]
        leftmost += int(index) + 1

        num += digits[i] * 10 ** (n - i - 1)

    return num


if __name__ == "__main__":
    main()

# 17314 is too high
