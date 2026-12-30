def solve():
    n, m = map(int, input().split())
    x, y = map(int, input().split())
    if x == 1 or x == n or y == 1 or y == m:
        print("Alice")
        return 

    remaining = m * n - 9
    if remaining % 2 == 1:
        print("Alice")
    else:
        print("Bob")



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()