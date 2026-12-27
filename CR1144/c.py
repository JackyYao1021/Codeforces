from heapq import heappop, heappush, heapify
def binary_search(arr, x, l, r):
    while abs(l - r) > 1:
        mid = (l + r) // 2
        if min(arr[mid], arr[mid-1]) <= x and max(arr[mid], arr[mid-1]) >= x:
            return mid
        
        elif arr[mid] < x:
            l = mid
        else:
            r = mid
    return min(l, r)+1

def solve():
    n, q = map(int, input().split())
    arr = list(map(int, input().split()))
    min_heap = [(x, i) for i, x in enumerate(arr)]
    max_heap = [(-x, i) for i, x in enumerate(arr)]
    heapify(min_heap)
    heapify(max_heap)
    
    for _ in range(q):
        query = input().split()
        if query[0] == "1":
            p = int(query[1])
            v = int(query[2])
            arr[p-1] = v
            heappush(min_heap, (v, p-1))
            heappush(max_heap, (-v, p-1))
        elif query[0] == "2":
            x = int(query[1])
            min_val, min_idx = min_heap[0]
            while arr[min_idx] != min_val:
                heappop(min_heap)
                min_val, min_idx = min_heap[0]
                
            
            max_val, max_idx = max_heap[0]
            while arr[max_idx] != -max_val:
                heappop(max_heap)
                max_val, max_idx = max_heap[0]
            
            if x < min(arr[min_idx], arr[max_idx]) or x > max(arr[min_idx], arr[max_idx]):
                print(-1)
                continue
            print(binary_search(arr, x, min_idx, max_idx))
            
            
                
                    
            
        
    




if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()