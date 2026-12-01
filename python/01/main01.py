from collections import Counter
from functools import reduce


def run_01_1(fname="input011.txt", top_n=3):
    with open(fname, "r") as f:
        numbers = [int(line.strip()) for line in f if line.strip()]

    counts = Counter(numbers)
    top_items = counts.most_common(top_n)
    prod = reduce(lambda accumulator, value: accumulator * value[0], top_items, 1)
    return prod


if __name__ == "__main__":
    res011 = run_01_1()  # (fname="sample.txt")
    print("the product is:", res011)
