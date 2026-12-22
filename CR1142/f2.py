from collections import defaultdict
def solve():
    n, k = map(int, input().split())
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
    
    if end - start > n-1:
        print(-1)
        return

    dp = [0] * (end - start + 1)
    dp[0] = float('inf')
    # [start, start + 1, ..., end]
    for i in range(1, n-1):
        if start < total[i] <= end:
            # use 1 to cut current or use 0 if it is already cut by previous
            dp[total[i] - start] = min(dp[total[i] - start]+1, dp[total[i] - start - 1])
    # print(dp)
    if dp[-2] > k:
        print(end - start)
    else:
        print(-1)
            
    
    
        

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
            
