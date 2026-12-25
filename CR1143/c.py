def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    arr = [float('inf')] + arr + [float('inf')]
    cnt = 0
        
    for i in range(1, n):
        if abs(arr[i] - arr[i+1]) > 1:
            print(-1)
            return 
        if arr[i] <= arr[i-1] and arr[i] <= arr[i+1]:
            cnt += 1
    if arr[n] <= arr[n-1] and arr[n] <= arr[n+1]:
            cnt += 1
    print(cnt)
    
        
        




if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()