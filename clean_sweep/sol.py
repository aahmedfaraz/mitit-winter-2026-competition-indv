import sys

def solve():
    lines = sys.stdin.read().strip().splitlines()
    idx = 0

    testcases = int(lines[idx])

    idx += 1
    results = []
    for _ in range(testcases):
        piles = list(map(int, lines[idx].split(" "))) # [ 1, 2, 3 ]
        results.append('YES' if (piles[0] + piles[2]) == piles[1] else 'NO')
        idx += 1

    print("\n".join(results))

if __name__ == "__main__":
    solve()