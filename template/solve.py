import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.aoc import read_input, lines, ints  # noqa: E402

DAY = __DAY__
EX1 = None  # đáp án mẫu phần 1 (ghi vào khi đọc đề)
EX2 = None  # đáp án mẫu phần 2


def part1(data: str):
    return None


def part2(data: str):
    return None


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
