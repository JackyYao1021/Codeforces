from collections import Counter
def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    crr = list(map(int, input().split()))
    
    ans = []
    dic = Counter(arr)
    
    # recursively check if the rest can be formed
    def check(fst, snd, dic, sub_crr):
        start = len(ans)
        for c in sub_crr:
            key = 2 * snd + c - fst
            
            if dic[key] <= 0:
                while len(ans) > start:
                    dic[ans.pop()] += 1
                return False
            dic[key] -= 1
            ans.append(key)
            fst, snd = snd, key
        print(*ans)
        return True
    
    
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            dic[arr[i]] -= 1
            dic[arr[j]] -= 1
            ans.append(arr[i])
            ans.append(arr[j])
            # print(ans)
            if check(arr[i], arr[j], dic, crr):
                return
            dic[arr[i]] += 1
            dic[arr[j]] += 1
            ans.pop()
            ans.pop()
    print(-1)
            

    


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()
        