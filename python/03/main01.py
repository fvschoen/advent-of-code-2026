def get_points(fname):

    with open(fname, "r", encoding="utf-8") as f:
        grid = [list(line.rstrip("\r\n")) for line in f if line.strip()]

    n, m = len(grid), len(grid[0])
    points = []

    for i in range(n):
        for j in range(m):
            if grid[i][j] == "#":
                points.append((i, j))

    return set(points)


def square_search(points):

    num_square = 0
    for p0 in points:
        for p1 in points:
            # grab a pair of points
            y0, x0 = p0
            y1, x1 = p1

            if (y0, x0) == (y1, x1):
                continue

            # horizontal, vertical displacement
            w = x1 - x0
            h = y1 - y0

            if h != 0 or w <= 0:
                continue

            # the other 2 corners would be
            y2, x2 = y0 + w, x0
            y3, x3 = y0 + w, x1

            # are they in our set of points?
            if (y2, x2) in points and (y3, x3) in points:
                num_square += 1
    return num_square


def run_03_1(fname="input031.txt"):

    points = get_points(fname)
    return square_search(points)


if __name__ == "__main__":
    res031 = run_03_1()  # (fname="sample.txt")
    print("the result is:", res031)
