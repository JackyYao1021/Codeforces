def solve():
    n, k = map(int, input().split())
    s = input().strip()

    cnt = 1 if s[0] == "o" else 0
    l_idx = -1
    
    for i in range(n-1, -1, -1):
        if s[i] == "l":
            l_idx = i
            break
        
    if l_idx == -1 and k == 0:
        print(0)
        return
    elif l_idx == -1 and k > 0:
        l_idx = n-1
        s = s[:-1] + "l"
        k -= 1
    # print(s)
    ans = 0
    for i in range(1, n-1):
        a = s[i]
        if a == "w" and (l_idx <= i) <= k:
           ans = max(ans, min(i, cnt + k - (l_idx <= i))) 
        elif a != "w" and (l_idx <= i) + 1 <= k:
            ans = max(ans, min(i, cnt + k - (l_idx <= i) - 1))
        if a == "o":
            cnt += 1
    if ans == 0:
        print(0)
    else:
        print(ans + 2)
    
    
        
        
        
        


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()