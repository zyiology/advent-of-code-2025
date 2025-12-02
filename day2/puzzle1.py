import math


def main():
    with open("day2/input.txt", "r") as file:
        id_ranges = file.read().split(",")

    sum = 0

    for id_range in id_ranges:
        print(id_range)
        start, end = id_range.split("-")
        start, end = int(start), int(end)

        for i in range(start, end + 1):
            if check_invalid(i):
                sum += i

    print(sum)


def _check_range(start: int, end: int):
    for i in range(start, end + 1):
        if check_invalid(i):
            print(i)


def check_invalid(num: int) -> bool:
    res = split_number(num)
    if res is None:
        return False

    first_half, second_half = res

    return first_half == second_half


def split_number(num: int) -> tuple[int, int] | None:
    num_digits = int(math.log10(num)) + 1
    if num_digits % 2 != 0:
        return None

    first_half = num // 10 ** (num_digits // 2)
    second_half = num % 10 ** (num_digits // 2)
    return first_half, second_half


if __name__ == "__main__":
    main()
