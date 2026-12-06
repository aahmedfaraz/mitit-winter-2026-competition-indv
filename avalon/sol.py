import sys
import heapq

def solve():
    lines = sys.stdin.read().strip().splitlines()
    idx = 0

    testcases = int(lines[idx])

    idx += 1
    results = []
    for _ in range(testcases):
        beavers = int(lines[idx])
        data = {}
        for beaver in range(1, beavers+1):
            data[beaver] = list(map(int, lines[idx+beaver].split(' ')))

        khrablog = []
        for criminals in data.values():
            a, b = criminals
            if a not in data[b] and b not in data[a]:
                heapq.heappush(khrablog, (a, b) if a <= b else (b, a))

        m = len(khrablog)
        results.append(str(m))
        if m > 0:
            while khrablog:
                a, b = heapq.heappop(khrablog)
                results.append(f"{a} {b}")
        idx += (beavers + 1)

    print("\n".join(results))

if __name__ == "__main__":
    solve()