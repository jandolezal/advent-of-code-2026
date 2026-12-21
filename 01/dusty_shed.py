"""
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
"""

import math
from collections import Counter


def load_data(filepath):
    with open(filepath) as f:
        data = [line.strip() for line in f]
    return data


def part1(data):
    top_three_ids = [id_ for id_, _ in Counter(data).most_common(3)]
    return math.prod(int(id_) for id_ in top_three_ids)


def part2(data):
    counter = Counter(data)
    bottom_three_ids = sorted(counter, key=counter.get)[:3]
    return math.prod(int(id_) for id_ in bottom_three_ids)


# 1
test_data = load_data("01/test_input.txt")
test_resutl1 = part1(test_data)

assert test_resutl1 == 186276, (
    f"Test result for part 1 should be 186276 not {test_resutl1}"
)

result1 = part1(load_data("01/input.txt"))

print(result1)


# 2
test_resutl2 = part2(test_data)

assert test_resutl2 == 193050, (
    f"Test result for part 2 should be 193050 not {test_resutl2}"
)

result2 = part2(load_data("01/input.txt"))
print(result2)
