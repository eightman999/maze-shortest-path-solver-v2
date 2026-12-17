import os

WALL = ord("#")
EXIT = ord("E")


def maze_distance(rows):
    stride = len(rows[0]) + 2
    border = b"#" * stride
    cells = border + b"".join(b"#" + row.encode() + b"#" for row in rows) + border

    start = cells.index(ord("S"))
    goal = cells.index(EXIT)

    seen = bytearray(len(cells))
    seen[start] = 1
    frontier = [start]
    depth = 0

    while frontier:
        depth += 1
        following = []
        for pos in frontier:
            for nxt in (pos - stride, pos + stride, pos - 1, pos + 1):
                if nxt == goal:
                    return depth
                if cells[nxt] != WALL and not seen[nxt]:
                    seen[nxt] = 1
                    following.append(nxt)
        frontier = following
    return -1


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dst, exist_ok=True)

    for fname in os.listdir(src):
        if not fname.endswith(".in"):
            continue
        with open(os.path.join(src, fname)) as f:
            data = f.read()
        out = []
        for chunk in data.strip("\n").split("\n\n"):
            rows = chunk.split("\n")
            if not rows[0]:
                continue
            out.append(str(maze_distance(rows)))
        with open(os.path.join(dst, fname[:-3] + ".out"), "w") as f:
            f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
