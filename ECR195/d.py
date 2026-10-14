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

def check(group, edges):
    if len(group) == 2:
        return True
    
    degrees = [len(edges[node]) for node in group]
    return (degrees.count(len(group) - 1) == 1 and degrees.count(1) == len(group) - 1)

def solve():
    n, m = map(int, input().split())
    dsu = DSU(n)
    
    edges = defaultdict(list)
    for _ in range(m):
        u, v = map(int, input().split())
        edges[u-1].append(v-1)
        edges[v-1].append(u-1)
        dsu.union(u-1, v-1)
    
    groups = defaultdict(list)
    for i in range(n):
        root = dsu.find(i)
        groups[root].append(i)
    check_cnt = 0
    for group in groups.values():
        if len(group) == 1:
            print("Brain Melt")
            return
        if check(group, edges):
            check_cnt += 1
    
    if check_cnt == 1 and len(groups.values()) == 1:
        print(2)
        return
    else:
        # print(check_cnt, len(groups.values()))
        print("Many")
        return
    



if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()