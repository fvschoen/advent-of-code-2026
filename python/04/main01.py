def load_barcodes(fname):
    with open(fname, "r", encoding="utf-8") as f:
        barcodes = [line.strip() for line in f.readlines()]
    return barcodes


def num_instr_for_barcode(barcode):
    barcode = barcode.strip()
    n = len(barcode)
    print("barcode", barcode, "has length", n)

    for k in range(1, n + 1, 1):
        pattern = [None] * k
        valid = True

        for i, c in enumerate(barcode):
            idx = i % k
            if c == "?":
                continue
            if pattern[idx] is None:
                pattern[idx] = c
            elif pattern[idx] != c:
                valid = False
                break

        if valid:
            res = "".join(c if c is not None else "r" for c in pattern)
            print("for barcode:", barcode)
            print("k, pattern =", k, res, "\n")
            return k  # , res

    return


def run_04_1(fname="input041.txt"):

    barcodes = load_barcodes(fname)
    total_instr = 0

    for barcode in barcodes:
        total_instr += num_instr_for_barcode(barcode)

    return total_instr


if __name__ == "__main__":
    res041 = run_04_1()  # (fname="sample.txt")
    print("the result is:", res041)
