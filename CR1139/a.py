def solve():
    n = int(input())
    s = input().strip()
    target = s[0]
    non_target_count = 0
    ans = 1
    for i in range(1, n):
        if s[i] != target:
            print(ans)
            return
        else:
            ans += 1
    print(ans)
            

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()