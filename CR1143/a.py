def solve():
    a, d, l, r, k = map(int, input().split())
    cnt = 0
    cur = a
    while cnt < k:
        if cur < l:
            cur += d
            cnt += 1
        elif cur > r:
            cur += d 
            cnt += 1
        else:
            cur = r + 1
    print(cur-d)



if __name__ == "__main__":
    t = int(input())
    for i in range(t):
        solve()