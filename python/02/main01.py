from pathlib import Path


def read_program(fname) -> str:
    return "".join(Path(fname).read_text(encoding="utf-8").split())


def run_02_1(fname="input021.txt", start="r"):

    color_idx = {c: idx for idx, c in enumerate("roygbv")}
    program = read_program(fname)

    pos = color_idx[start]
    total_dist = 0

    for next_c in program:
        target = color_idx[next_c]
        step = (target - pos) % 6 or 6
        total_dist += step
        pos = target

    return total_dist


if __name__ == "__main__":
    res021 = run_02_1()  # (fname="sample.txt")
    print("the distance is:", res021)
