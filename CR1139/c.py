from collections import defaultdict
def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    
    prefix_sum_count = defaultdict(int)
    prefix_sum = arr[0]
    prefix_sum_count[prefix_sum] += 1
    total = sum(arr)
    cnt = 0
    # left * right = mid
    # left + mid + right = total
    # left + left * right + right = total  
    # (left + 1) * (right + 1) = total + 1 
    for i in range(1, n-1):
        # left + 1 = total + 1 / (right + 1)
        if total - arr[i] - prefix_sum + 1 == 0:
            if total + 1 == 0:
                cnt += i
        elif (total + 1) % (total - arr[i] - prefix_sum + 1) == 0:
            left = ((total + 1) // (total - arr[i] - prefix_sum + 1)) - 1
            cnt += prefix_sum_count[left]
            
        prefix_sum += arr[i]
        prefix_sum_count[prefix_sum] += 1

    print(cnt)
            
        



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()