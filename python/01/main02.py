from collections import Counter
from functools import reduce


def least_common(counts: Counter, n: int = 3):
    return sorted(counts.items(), key=lambda pair: (pair[1], pair[0]))[:n]


def run_01_2(fname="input011.txt", top_n=3):
    with open(fname, "r") as f:
        numbers = [int(line.strip()) for line in f if line.strip()]

    counts = Counter(numbers)
    infreq_items = least_common(counts, top_n)
    prod = reduce(lambda accumulator, value: accumulator * value[0], infreq_items, 1)
    return prod


if __name__ == "__main__":
    res011 = run_01_2()  # (fname="sample.txt")
    print("the product is:", res011)
