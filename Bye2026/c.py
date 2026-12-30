from collections import Counter
def solve():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    mx = max(arr)
    mask = 0
    ans = 0
    for i in range(mx.bit_length() - 1, -1, -1):
        mask |= (1 << i)
        counter = Counter([a & mask for a in arr])
        if counter.values():
            if max(counter.values()) >= k:
                continue
        mask ^= (1 << i)
        ans |= (1 << i)
    print(ans)
                




if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()