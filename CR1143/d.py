import heapq
def find_next(a):
    return a + (a & -a)

def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    arr.sort()
    
    keys = list(counter.keys())
    heapq.heapify(keys)
    ans = 0
    while keys:
        key = heapq.heappop(keys)
        if len(keys) == 0:
            ans += ((counter[key]-1) * counter[key]) // 2
            break
        
        if counter[key] == 1:
            continue
        else:
            ans += counter[key]-1
            nxt = find_next(key)
            if nxt not in counter:
                heapq.heappush(keys, nxt)
                counter[nxt] = 0
            counter[nxt] += counter[key]-1
    print(ans)
            
    




if __name__ == "__main__":
    t = int(input())
    for i in range(t):
        solve()