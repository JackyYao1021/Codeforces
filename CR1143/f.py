def solve():
    n  = int(input())
    arr = list(map(int, input().split()))
    ans = 0
    cur_min = float('inf')
    cur_cnt = 0
    for i in range(n):
        cur_min = min(cur_min, arr[i])
        cur_cnt += 1
        if cur_min <= cur_cnt:
            ans += 1
            cur_min = float('inf')
            cur_cnt = 0
    print(ans)
        
        




if __name__ == "__main__":
    t = int(input())
    for i in range(t):
        solve()
        