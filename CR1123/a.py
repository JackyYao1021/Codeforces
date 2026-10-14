def solve():
    n, c = input().split()
    n = int(n)
    arr = input()
    
    
    cnt = 0
    for i in range(n // 2):
        if arr[i] == arr[n-i-1]:
            # print(i, n-i-1)
            continue
        if arr[i] == c or arr[n-i-1] == c:
            cnt += 1
        else:
            cnt += 2
    print(cnt)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()