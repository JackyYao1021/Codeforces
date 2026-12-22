def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    
    mx = max(arr)
    if arr[0] == mx or arr[n - 1] == mx:
        print(mx - 1)
    else:
        print(mx - 2)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()    