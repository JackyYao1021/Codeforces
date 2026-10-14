from collections import defaultdict

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)

        if rootX != rootY:
            if self.rank[rootX] > self.rank[rootY]:
                self.parent[rootY] = rootX
            elif self.rank[rootX] < self.rank[rootY]:
                self.parent[rootX] = rootY
            else:
                self.parent[rootY] = rootX
                self.rank[rootX] += 1



def solve():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    dsu = DSU(n)
    
    
    for i, a in enumerate(arr):
        dsu.union(i, a-1)
        
    groups = defaultdict(list)
    for i in range(n):
        root = dsu.find(i)
        groups[root].append(i)
    
    counter = defaultdict(int)
    for group in groups.values():
        counter[len(group)] += 1
    
    mx_len = max(counter.keys())
    
    
    require = 0
    sm = 0
    
    keys = sorted(counter.keys(), reverse=True)
    for key in keys:
        if require < k:
            if key == k:
                sm += (key-1) * min(counter[key]-1, (k - require))
                require += min(counter[key]-1, (k - require))
            else:
                sm += (key-1) * min(counter[key], (k - require))
                require += min(counter[key], (k - require))

    if sm > k:
        print("Bob")
        return
    
    if mx_len > 1 + k:
        print("Bob")
        return 
    
    if mx_len == 1 + k:
        # print("a")
        print("Alice" if counter[1] % (k+1) != 0 else "Bob")
        return 

    print("Alice")
    
    
        


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()