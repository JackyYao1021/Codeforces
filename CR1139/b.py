def solve():
    x, k = map(int, input().split())
    
    min_value = ((k+1) // 2) * 1 + (k - ((k+1) // 2)) * 2
    max_value = ((k+1) // 2) * 3 + (k - ((k+1) // 2)) * 2

    if min_value <= x <= max_value:
        print("YES")
    else:
        print("NO")

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()