from collections import Counter
def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    counter = Counter(arr)
    keys = sorted(counter.keys(), reverse=True)
    ans = [0] * n
    ans_idx = 0
    key_idx = 0
    mx_cnt = 0
    while ans_idx < n:
        while key_idx < len(keys) and counter[keys[key_idx]] == 0:
            key_idx += 1
        if key_idx >= len(keys):
            break
        mx_cnt = counter[keys[key_idx]]
        for i in range(counter[keys[key_idx]]):
            ans[ans_idx] = keys[key_idx]
            ans_idx += 1
        key_idx += 1
        for key_idx_new in range(key_idx, len(keys)):
            tmp_cnt = 0
            while counter[keys[key_idx_new]] > 0 and tmp_cnt < mx_cnt:
                counter[keys[key_idx_new]] -= 1
                ans[ans_idx] = keys[key_idx_new]
                ans_idx += 1
                tmp_cnt += 1
    print(*ans)
        
        
    
    





if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()