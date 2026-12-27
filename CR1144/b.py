def solve():
    n, m, l1, r1, l2, r2 = map(int, input().split())

    #fish: n0 = n, n1 = n0 - l1 - 1 > 0 
    # cat m0 = m, m1 = m0 - l2 - 1 > 0
    # fish: n1 = n - l1 - 1, n2 = n1 + l2 - l1 - 1 > 0 
    # n2 = n - l1 - 1 + l2 - l1 - 1 = n + l2 - 2 * l1 - 2 > 0 step 2 for fish
    # cat: m1 = m - l2 - 1, m2 = m1 + l1 - l2 - 1 > 0
    # m2 = m - l2 - 1 + l1 - l2 - 1 = m + 2*l1 - 2 * l2 - 2 > 0 step 2 for cat
    # step x for fish = n + (x-1) * l2 - x * l1 - x > 0
    # x = (n - l2) / (l1 - l2 + 1) 
    if n <= l1:
        print("Cat")
        return
    
    if l1 - l2 + 1 <= 0:
        print("Fish")
        return
    else:
        x_fish = (n - l2) // (l1 - l2 + 1)
    if l2 - l1 + 1 <= 0:
        print("Cat")
        return
    else:
        x_cat = m // (l2 - l1 + 1)
    if x_fish <= x_cat:
        print("Cat")
    else:
        print("Fish")




if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()