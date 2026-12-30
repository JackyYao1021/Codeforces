def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    set_sum = set()
    for i in range(n):
        for j in range(n):
            set_sum.add(arr[i] + arr[j])
    ans = 0
    for a in arr:
        if a in set_sum:
            ans += 1
    print(ans)
        





if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
        