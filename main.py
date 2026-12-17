import os

WALL_BYTE = 35   # '#'
START_BYTE = 83  # 'S'
EXIT_BYTE = 69   # 'E'


def solve_maze(lines):
    width = len(lines[0]) + 2
    fence = b"#" * width
    board = bytearray(fence)
    for line in lines:
        board += b"#" + line.encode() + b"#"
    board += fence

    origin = board.index(START_BYTE)
    target = board.index(EXIT_BYTE)

    visited = bytearray(len(board))
    visited[origin] = 1
    queue = [origin]
    head = 0
    distance = 0

    while head < len(queue):
        distance += 1
        for _ in range(len(queue) - head):
            pos = queue[head]
            head += 1
            for delta in (-width, width, -1, 1):
                nxt = pos + delta
                if nxt == target:
                    return distance
                if board[nxt] != WALL_BYTE and not visited[nxt]:
                    visited[nxt] = 1
                    queue.append(nxt)
    return -1


def process_file(src_path, dst_path):
    with open(src_path) as fh:
        text = fh.read()

    results = []
    for block in text.strip("\n").split("\n\n"):
        lines = block.split("\n")
        if not lines[0]:
            continue
        results.append(str(solve_maze(lines)))

    with open(dst_path, "w") as fh:
        fh.write("\n".join(results) + "\n")


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    for name in os.listdir(input_dir):
        if not name.endswith(".in"):
            continue
        process_file(
            os.path.join(input_dir, name),
            os.path.join(output_dir, name[:-3] + ".out"),
        )


if __name__ == "__main__":
    main()
