import sys
import time
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.aoc import read_input, lines, ints  # noqa: E402

DAY = 1
EX1 = 186276  # đáp án mẫu phần 1
EX2 = 193050  # đáp án mẫu phần 2

# Part 1
from collections import Counter
from math import prod

# Part 2


def part1(data: str):
    nums = ints(data) # nums = [array(int)]
    c = Counter(nums) # c = map<int,int> {1: 2, 2: 3, ...}
    res = 1

    for key, value in c.most_common(3):
        res = res * key
    return res


def part2(data: str):
    nums = ints(data)
    c = Counter(nums)
    res = 1

    for key,value in c.most_common()[-3:]:
        res = res*key

    return res


def check(name, got, want):
    if want is None:
        return ""
    return "  [OK]" if got == want else f"  [SAI, cần {want}]"


if __name__ == "__main__":
    ex = "ex" in sys.argv[1:]
    data = read_input(DAY, example=ex)
    for name, fn, want in (("Part 1", part1, EX1), ("Part 2", part2, EX2)):
        t = time.perf_counter()
        got = fn(data)
        ms = (time.perf_counter() - t) * 1000
        print(f"{name}: {got}{check(name, got, want) if ex else ''}  ({ms:.1f} ms)")
