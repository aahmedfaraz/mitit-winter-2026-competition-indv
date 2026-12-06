import sys

def solve():
    lines = sys.stdin.read().strip().splitlines()
    idx = 0

    testcases = int(lines[idx])

    idx += 1
    results = []
    for _ in range(testcases):
        results.append(lines[idx])
        idx += 1

    print("\n".join(results))

if __name__ == "__main__":
    solve()