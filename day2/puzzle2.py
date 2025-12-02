import math
import logging

logging.basicConfig(level=logging.INFO, filename="day2/puzzle2.log")

logger = logging.getLogger(__name__)

# compared to puzzle1
# now, i can't just split the number in half
# i have to split it by all possible divisors
# so first I have to get the number of digits,
# then find what the divisors are
# then split the number by those divisors
# so i need another function for arbitrary splitting by any divisor
# i.e. 12 digit long number should be split by 2, 3, 4 and 6


def main():
    with open("day2/input.txt", "r") as file:
        id_ranges = file.read().split(",")

    sum = 0

    for id_range in id_ranges:
        logger.info(id_range)
        start, end = id_range.split("-")
        start, end = int(start), int(end)

        for i in range(start, end + 1):
            if check_invalid(i):
                sum += i

    logger.info(sum)


def _check_range(start: int, end: int):
    for i in range(start, end + 1):
        if check_invalid(i):
            logger.info(i)


def check_invalid(num: int) -> bool:
    num_digits = int(math.log10(num)) + 1
    if num_digits < 2:
        return False
    divisors = get_divisors(num_digits)
    for divisor in divisors:
        res = split_number(num, divisor)

        # if all the splits are equal, return true
        if res is not None and len(set(res)) == 1:
            logger.info(f"invalid: {res}")
            return True
    return False


def split_number(num: int, divisor: int) -> list[int] | None:
    num_digits = int(math.log10(num)) + 1
    if num_digits % divisor != 0:
        return None

    len_of_unit = int(num_digits / divisor)
    res = []
    for i in range(divisor):
        res.append(get_last_x_digits(num, len_of_unit))
        num = get_first_x_digits(num, num_digits - len_of_unit, num_digits)
        num_digits -= len_of_unit
    return res


def get_first_x_digits(num: int, x: int, num_digits: int) -> int:
    return num // 10 ** (num_digits - x)


def get_last_x_digits(num: int, x: int) -> int:
    return num % 10**x


CACHE_DIVISORS = {}


def get_divisors(num: int) -> list[int]:
    """
    Get list of divisors for a given number, excluding 1. CANNOT EXCLUDE THE NUMBER ITSELF
    """
    if num in CACHE_DIVISORS:
        return CACHE_DIVISORS[num]

    small = []
    large = []

    limit = math.isqrt(num)
    for i in range(2, limit + 1):
        if num % i == 0:
            small.append(i)
            if i != num // i:
                large.append(num // i)

    large.reverse()
    res = small + large + [num]
    CACHE_DIVISORS[num] = res
    return res


if __name__ == "__main__":
    main()

# 73686268041 is too low? - i forgot to count the number itself as a divisor, so i missed all same number cases, e.g. 1111
# 73694270733 is too high? - i forgot to exclude the number itself as a divisor if the number is 1, so i counted 1, 2, 3 etc. as invalid ids
# 73694270688 is the answer
