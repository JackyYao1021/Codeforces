def solve():
    n = int(input())
    xrr = list(map(int, input().split()))
    yrr = list(map(int, input().split()))
    
    dp = [[0, 0] for _ in range(n+1)]
    # [sunny left, opponent left]
    for i in range(n-1, -1, -1):
        dp[i][0] = max(dp[i+1][1], dp[i+1][0] + xrr[i] - yrr[i])
        dp[i][1] = min(dp[i+1][0], dp[i+1][1] - (xrr[i] - yrr[i]))
    
    if dp[0][0] > 0:
        print("Sunny")
    elif dp[0][0] == 0:
        print("Draw")
    else:
        print("Aubrey")



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()