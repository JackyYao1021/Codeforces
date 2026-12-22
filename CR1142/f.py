def solve():
    n = int(input())
    xs = []
    hs = []
    total = []
    for _ in range(n):
        x, h = map(int, input().split())
        xs.append(x)
        hs.append(h)
        total.append(x + h)
    
    end = total[n-1]
    start = total[0]
    if start >= end:
        print(0)
        return

    cur = start
    for i in range(1, n):
        if total[i] == cur + 1:
            cur = total[i]
    if cur >= end:
        print(end - start)
    else:
        print(-1)

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
            
