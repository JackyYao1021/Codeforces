def solve():
    a, x, k = map(int, input().split())
    l = 1
    r = 1
    def check(q):
        return a + (k+1) * q * x > (k+1) * (2**q - 1)
    
    while check(r):
        l = r
        r *= 2
    
    while l < r:
        mid = (l + r + 1) // 2
        if check(mid):
            l = mid
        else:
            r = mid-1
    
    delta = a + (k+1) * l * x - (k+1) * (2**l - 1)
    remain = min(k, (delta - 1) // (2**l - x))
    print(a + ((k+1) * l + remain) * x)



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()