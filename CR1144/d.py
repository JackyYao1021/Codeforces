MOD = 998244353
def solve():
    n, m = map(int, input().split())
    arr = list(map(int, input().split()))
    ans = 1
    for i, a in enumerate(arr):
        ans = (ans * min(i+1, m-a+1)) % MOD
    print(ans)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()