def main():
    with open("day1/code.txt", "r") as file:
        lines = file.read().splitlines()

    # with open("day1/testcase.txt", "r") as file:
    #     lines = file.read().splitlines()

    index = 50
    print(index)
    zero_count = 0
    for line in lines:
        num = int(line[1:])
        if line[0] == "L":
            num = -num
        index, count = adjust_index(index, num)

        print(index)
        zero_count += count

    print(f"zero_count: {zero_count}")


def adjust_index(index: int, num: int) -> tuple[int, int]:
    count = 0
    orig_index = index

    index += num
    # print(f"raw adjust: {index}")
    went_negative = False

    while index < 0:
        count += 1
        print("count")
        index += 100
        went_negative = True

    if went_negative and orig_index == 0:
        count -= 1

    while index > 100:
        count += 1
        print("count")
        index -= 100

    if index == 100:
        index = 0
    if index == 0:
        count += 1
        print("count")
    return index, count


# problem is if i'm at 50, i spin to 100, i will count once when i -100, and count again because it's at 0
# even though it should only count once

if __name__ == "__main__":
    main()
