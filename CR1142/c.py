def solve():
    n, s = map(int, input().split())
    ans = [i for i in range(1, n + 1)]
    total = sum(ans)
    if total > s:
        print(-1)
        return
    else:
        remaining = s - total
        idx = len(ans) - 1
        times = remaining // n
        for i in range(len(ans)):
            ans[i] += times
        remaining -= times * n
        while remaining:
            ans[idx] += 1
            remaining -= 1
            idx = (idx - 1) % n

        print(*ans)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()