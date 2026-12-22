def solve():
    s = input().strip()
    if s[-1] == "L":
        print(-1)
        return

    l = 1
    for i in range(len(s)-1, -1, -1):
        if s[i] == "S":
            l *= 2
            l += 1
        else:
            l += 1
    print(l)
    return



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()