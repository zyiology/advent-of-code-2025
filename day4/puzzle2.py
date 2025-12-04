import numpy as np


def main():
    with open("day4/input.txt", "r") as file:
        lines = file.read().splitlines()

    data = parse_data(lines)
    count = 0
    while True:
        data, removed = clear_rolls(data)
        count += removed
        if removed == 0:
            break

    print(count)


def clear_rolls(arr: np.ndarray) -> tuple[np.ndarray, int]:
    # mark accessible as 2, return tuple of (arr with removed rolls, count of removed rolls)
    dupe = np.copy(arr).astype(int)
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            if arr[i][j] and is_accessible(i, j, arr):
                dupe[i][j] = 2

    return (dupe == 1), (dupe == 2).sum()


def is_accessible(i: int, j: int, data: np.ndarray) -> bool:
    count = 0
    if i - 1 >= 0:
        if j - 1 >= 0:
            count += data[i - 1][j - 1]
        if j + 1 < data.shape[1]:
            count += data[i - 1][j + 1]
        count += data[i - 1][j]
    if i + 1 < data.shape[0]:
        if j - 1 >= 0:
            count += data[i + 1][j - 1]
        if j + 1 < data.shape[1]:
            count += data[i + 1][j + 1]
        count += data[i + 1][j]
    if j - 1 >= 0:
        count += data[i][j - 1]
    if j + 1 < data.shape[1]:
        count += data[i][j + 1]
    # print(f"i: {i}, j: {j}, count: {count}")
    return count < 4


def parse_data(data: list[str]) -> np.ndarray:
    h = len(data)
    w = len(data[0])

    # join into one big string, turn into bytes
    buf = "".join(data).encode("ascii")

    # create 1d array of characters, reshape to 2D
    chars = np.frombuffer(buf, dtype="S1").reshape((h, w))

    # compare to @ to get boolean array
    arr = chars == b"@"

    return arr


if __name__ == "__main__":
    main()
