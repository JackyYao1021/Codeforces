def solve():
    a, b = map(int, input().split())
    
    # return n
    # n + b <= a
    # n <= a - b
    # n >= b
    
    if a - b <= 0:
        print(-1)
        return
    print(min(b, a - b))



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()