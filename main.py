import os
import glob

def solve():
    input_files = glob.glob("/input/*.in")
    if not input_files:
        return
    input_file = input_files[0]
    base_name = os.path.splitext(os.path.basename(input_file))[0]
    output_file = f"/output/{base_name}.out"

    with open(input_file, "r") as f:
        lines = f.read().splitlines()
    
    if not lines:
        return

    n = int(lines[0])
    k = int(lines[1])
    forbidden = set()
    for i in range(2, 2 + k):
        parts = lines[i].split()
        if len(parts) == 2:
            forbidden.add((int(parts[0]), int(parts[1])))

    ans = 0

    def dfs(row, cols, ld, rd):
        nonlocal ans
        if row == n:
            ans += 1
            return
        valid = ((1 << n) - 1) & ~(cols | ld | rd)
        while valid:
            bit = valid & -valid
            col = (bit).bit_length() - 1
            valid ^= bit
            if (row, col) not in forbidden:
                dfs(row + 1, cols | bit, (ld | bit) << 1, (rd | bit) >> 1)

    dfs(0, 0, 0, 0)

    with open(output_file, "w") as f:
        f.write(str(ans) + "\n")

if __name__ == "__main__":
    solve()
