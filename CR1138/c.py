def solve():
    n = int(input())
    s = input().strip()
    if n % 2 == 1:
        print("NO")
        return

    for i in range(n-1):
        if s[i] == s[i+1]:
            print("YES")
            return
    print("NO")
    return 



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()