import sys

def solve():
    lines = sys.stdin.read().strip().splitlines()
    idx = 0

    testcases = int(lines[idx])

    idx += 1
    results = []
    for _ in range(testcases):
        s = lines[idx]
        nums = []
        for ch in s:
            nums.append(int(ch))

        n = len(nums)

        # print("Original", nums)
        if n == 0:
            results.append('YES')
            idx += 1
            continue
        if n == 1:
            results.append('YES' if nums[0] == 6 else 'NO')
            idx += 1
            continue

        i = 0
        num = 0
        while i < n:
            if num == 0 and nums[i] == 0:
                i += 1
                continue
            num *= 10
            num += nums[i]
            # print(num, nums)

            if num < 9:
                if num == 6:
                    nums[i] = 0
                    num = 0
            else:
                if num % 6 == 0:
                    num = 0
                    j = i
                    while j >= 0 and nums[j] != 0:
                        nums[j] = 0
                        j -= 1
            # print("leaving", nums)
            i += 1

        # print('======================')
        sumval = sum(nums)
        results.append("YES" if sumval == 0 else "NO")
        idx += 1

    print("\n".join(results))

if __name__ == "__main__":
    solve()