from collections import defaultdict

def solve():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    
    prefix_sum = [0] * (n + 1)
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + arr[i]
    
    cnt = defaultdict(int)
    ans = 0
    for i in range(k, n+1):
        ans += cnt[prefix_sum[i] % k]
        cnt[prefix_sum[i - k] % k] += 1
        
    print(ans)
    


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()