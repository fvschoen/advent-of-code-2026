from collections import Counter
from pathlib import Path


def read_program(fname) -> str:
    return Counter("".join(Path(fname).read_text(encoding="utf-8").split()))


def run_02_2(fname="input021.txt", start="r"):
    colors = "roygbv"
    color_idx = {c: idx for idx, c in enumerate(colors)}
    remaining = read_program(fname)

    pos = color_idx[start]
    total_dist = 0

    for _ in range(remaining.total()):
        for step in range(6, 0, -1):
            target = (pos + step) % 6
            ch = colors[target]
            if remaining[ch] > 0:
                remaining[ch] -= 1
                total_dist += step
                pos = target
                break

    return total_dist


if __name__ == "__main__":
    res021 = run_02_2()  # (fname="sample.txt")
    print("the distance is:", res021)
