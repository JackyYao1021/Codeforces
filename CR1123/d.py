def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    
    arr_pos = [(arr[i], i) for i in range(n)]
    arr_pos.sort(key=lambda x: x[0])
    left_idx = 0
    right_idx = n - 1
    
    for val, pos in arr_pos:
        if pos % 2 == left_idx % 2:
            left_idx += 1
        elif pos % 2 == right_idx % 2:
            right_idx -= 1
        else:
            print("NO")
            return
    print("YES")
    


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()