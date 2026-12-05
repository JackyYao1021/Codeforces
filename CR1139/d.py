from collections import defaultdict
def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    bit_count = defaultdict(int)
    bit_or = defaultdict(int)
    total_or = 0
    for a in arr:
        total_or |= a
        for i in range(a.bit_length()):
            if a & (1 << i):
                bit_count[i] += 1
                bit_or[i] |= a
    
    dp = [float('inf')] * 128
    dp[0] = 0
    values = set(arr)
    for i in range(128):
        for k in values:
            rest = i & ~k
            dp[i] = min(dp[i], dp[rest] + 1)

    mn = n
    for k, v in bit_count.items():
        required = total_or & ~bit_or[k] >> (k + 1) << (k + 1)
        mn = min(mn, dp[required] + v)

    print(n - mn)
 
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()