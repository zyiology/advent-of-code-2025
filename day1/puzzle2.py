def main():
    with open("day1/code.txt", "r") as file:
        lines = file.read().splitlines()

    index = 50
    zero_count = 0
    for line in lines:
        num = int(line[1:])
        if line[0] == "L":
            num = -num
        index, count = adjust_index(index, num)
        zero_count += count
        if index == 0:
            zero_count += 1

    print(zero_count)


# 6845 is too high?
# count is wrong ig


def adjust_index(index: int, num: int) -> tuple[int, int]:
    count = 0
    index += num
    while index < 0:
        index += 100
        count += 1
    while index > 99:
        index -= 100
        count += 1
    return index, count


if __name__ == "__main__":
    main()
