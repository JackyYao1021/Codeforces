import heapq
def solve():
    n, m = map(int, input().split())
    arr = list(map(int, input().split()))
    brr = list(map(int, input().split()))
    
    arr.sort(reverse=True)
    brr.sort(reverse=True)

    score = 0
    ans = -float('inf')
    mn_len = min(n, m)
    for i in range(mn_len):
        score += 2 * arr[i] + 2 * brr[i]
        ans = max(ans, score - min(arr[i], brr[i]))
        if n > i+1:
            ans = max(ans, score + arr[i+1])
        if m > i+1:
            ans = max(ans, score + brr[i+1])
    print(ans)
        
        



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
        