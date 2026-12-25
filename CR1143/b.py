from collections import defaultdict
def solve():
    n, m = map(int, input().split())
    dic = defaultdict(int)
    digits_cnt = [0] * m
    for i in range(n):
        row = input().strip()
        x = 0
        for j in range(m):
            if row[j] == '#':
                x |= (1 << j)
                digits_cnt[j] += 1
        dic[x] += 1
    
    for _ in range(n):
        tmp = 0
        for j in range(m):
            if digits_cnt[j] > 0:
                tmp |= (1 << j)
                digits_cnt[j] -= 1
        if dic[tmp] > 0:
            dic[tmp] -= 1
        else:
            print("NO")
            return
    print("YES")



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()