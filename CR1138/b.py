def solve():
    n, k, p = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort()
    ans = 0
    idx = 0
    while idx+k <= n and sum(arr[idx:idx+k]) <= p:
        ans += p
        idx += k
    ans += sum(arr[idx:])
    print(ans)
    
        


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()