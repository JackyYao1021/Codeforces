def solve():
    s = input()
    
    stack = []
    cnt = 1
    cur = s[0]
    for i in range(1, len(s)):
        if s[i] == cur:
            cnt += 1
        else:
            stack.append(cnt)
            cnt = 1
            cur = s[i]
    stack.append(cnt)
    ans = 1
    add_one = False
    add_three = False
    for i, a in enumerate(stack):
        if a >= 3:
            add_three = True
        elif a == 1 and (0 < i < len(stack) - 1):
            add_one = True
    if add_one:
        ans += 1
    if add_three:
        ans += 1
    print(ans)
    return 
                
        




if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()