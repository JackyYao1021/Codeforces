from collections import Counter
def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    crr = list(map(int, input().split()))
    
    ans = []
    dic = Counter(arr)
    
    # recursively check if the rest can be formed
    # pi = 2 * p_(i-1) - p_(i-2) + c_(i-2)
    
    for i in range(n):
        for j in range(n):            
            
            if i == j:
                continue
            ans = []
            available = [True] * (n+1)
            
            ans.append(arr[i])
            ans.append(arr[j])
            available[i+1] = False
            available[j+1] = False
            
            while len(ans) < n:
                next_val = 2 * ans[-1] - ans[-2] + crr[len(ans) - 2]            
                if 0 < next_val <= n and available[next_val]:
                    ans.append(next_val)
                    available[next_val] = False
                else:
                    break
                
            if len(ans) == n:
                print(" ".join(map(str, ans)))
                return
            
    print(-1)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
        