# plan:
# 1. sort and merge ranges (remove redundancies/overlaps)
# 2. for a given id, use binary search to check if it's in any ranges


def main():
    with open("day5/input.txt", "r") as file:
        lines = file.read().splitlines()

    ids_to_check = []
    for i in range(len(lines) - 1, -1, -1):
        # empty line demarcates end of ids to check
        if lines[i] == "":
            lines.pop(i)
            break
        if "-" not in lines[i]:
            ids_to_check.append(int(lines.pop(i)))

    id_ranges = [list(map(int, line.split("-"))) for line in lines]

    id_ranges.sort(key=lambda x: x[0])

    print("id ranges:", id_ranges)
    print("ids to check:", ids_to_check)

    merged_ranges = [id_ranges.pop(0)]
    for i in range(len(id_ranges)):
        # if start of current range is less than or equal to (end of last range+1), merge
        if id_ranges[i][0] <= merged_ranges[-1][1] + 1:
            merged_ranges[-1][1] = max(merged_ranges[-1][1], id_ranges[i][1])
        else:
            merged_ranges.append(id_ranges[i])

    print("merged ranges:", merged_ranges)

    # get total number of ids within ranges
    count_in_range = 0
    for i in range(len(merged_ranges)):
        count_in_range += merged_ranges[i][1] - merged_ranges[i][0] + 1
    print(count_in_range)


def binary_search_range(id: int, ranges: list[list[int]]) -> bool:
    # if id is less than start of first range or larger than end of last range, return false
    if id < ranges[0][0] or id > ranges[-1][1]:
        return False

    left = 0
    right = len(ranges) - 1
    while left <= right:
        mid = (left + right) // 2
        if ranges[mid][0] <= id <= ranges[mid][1]:
            return True
        elif id < ranges[mid][0]:
            right = mid - 1
        else:
            left = mid + 1
    return False


if __name__ == "__main__":
    main()
