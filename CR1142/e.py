def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    if n == 2:
        print(abs(arr[0] - arr[1]))
        return
    dp = [[0, 0] for _ in range(n)]
    # [to left, stay,] no to right as it just a shift of to left
    dp[1][0] = abs(arr[0] - arr[1])
    dp[1][1] = abs(arr[0] - arr[1])
    dp[2][0] = abs(arr[1] - arr[2]) + abs(arr[0] - arr[2])
    dp[2][1] = dp[1][0] + min(abs(arr[2] - arr[0]), abs(arr[2] - arr[1]))
    for i in range(3, n):
        dp[i][0] = abs(arr[i] - arr[i - 1]) + min(dp[i-2][0] + abs(arr[i]-arr[i-3]), dp[i-2][1] + abs(arr[i]-arr[i-2]))
        dp[i][1] = min(dp[i-1][0] + abs(arr[i]-arr[i-2]), dp[i-1][1] + abs(arr[i]-arr[i-1]))

    print(min(dp[n - 1][0], dp[n - 1][1]))    

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()