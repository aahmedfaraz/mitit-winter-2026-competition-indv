import sys

def solve():
    lines = sys.stdin.read().strip().splitlines()
    idx = 0

    testcases = int(lines[idx])

    idx += 1
    results = []
    for _ in range(testcases):
        idx += 1
        jumps = list(map(int, lines[idx].split(' ')))
        n = len(jumps)
        summ = sum(jumps)
        gap = summ - n
        start = 1_000_000_000 % n
        finish = start - gap
        if finish < 1:
            finish = n - finish
        results.append(str(finish))
        idx += 1

    print("\n".join(results))

if __name__ == "__main__":
    solve()