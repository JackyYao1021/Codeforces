def solve():
    l, a, b = map(int, input().split())
    pos = set()
    x = 0
    while x not in pos:
        pos.add(x)
        x = (x + a) % l
    
    ans = 1
    x = b % l 
    while x != 0:
        if x in pos:
            ans += 1
        x = (x + b) % l
    print(ans)
    
        
        


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()