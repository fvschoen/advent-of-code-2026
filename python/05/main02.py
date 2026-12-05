from collections import deque


def load_buttons(fname):
    with open(fname, "r") as f:
        return f.read().split()


def push_button(val, but):
    but = but.strip()[1:-1]

    if but == "oct":
        next_ = int(oct(val)[2:])
    elif but == "bksp":
        next_ = val // 10
    elif "->" in but:
        src, dest = but.split("->", 1)
        next_ = int(str(val).replace(src, dest))
    elif but.startswith("*"):
        next_ = val * int(but[1:])
    elif but.startswith("/"):
        next_ = val // int(but[1:])
    else:
        next_ = int(f"{val}{but}")

    return val if next_ > 9999 else next_


def sum_reachable(buttons, max_len=3):

    vis = {0}
    queue = deque([(0, 0)])

    while queue:
        val, press = queue.popleft()
        if max_len is not None and press == max_len:
            continue
        for but in buttons:
            next_ = push_button(val, but)
            if next_ not in vis:
                vis.add(next_)
                queue.append((next_, press + 1))

    return sum(vis)


def run_05_2(fname="input051.txt"):

    buttons = load_buttons(fname)
    res = sum_reachable(buttons, max_len=None)

    return res


if __name__ == "__main__":
    res052 = run_05_2()  # (fname="sample.txt")
    print("the result is:", res052)
