def main():
    with open("day1/code.txt", "r") as file:
        lines = file.read().splitlines()

    index = 50
    zero_count = 0
    for line in lines:
        num = int(line[1:])
        if line[0] == "L":
            num = -num
        index = adjust_index(index, num)
        print(index)
        if index == 0:
            zero_count += 1

    print(zero_count)


def adjust_index(index: int, num: int) -> int:
    index += num
    while index < 0:
        index += 100
    while index > 99:
        index -= 100
    return index


if __name__ == "__main__":
    main()
