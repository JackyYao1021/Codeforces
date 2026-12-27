def solve():
    n = int(input())
    s = input()
    cnt = 0
    prev = s[0]
    seg = []
    if prev == 'R':
        cnt += 1
    for i in range(1, n):
        if s[i] == 'R':
            cnt += 1
        elif s[i] == 'B' and prev == "R":
            seg.append(cnt)
            cnt = 0
        prev = s[i]
    seg.append(cnt)
    ans = s.count('B')
    for a in seg:
        ans += a // 2
    print(ans)
            
            


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()