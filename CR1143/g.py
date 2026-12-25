from collections import deque

def solve():
    n = int(input())
    arr = [0] + list(map(int, input().split()))

    graph = [[] for _ in range(n+1)]
    degree = [0] * (n+1)

    for _ in range(n-1):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)
        degree[u] += 1
        degree[v] += 1

    q = deque()

    for i in range(1, n+1):
        if degree[i] == 1:
            q.append(i)

    ans = n

    while q:
        u = q.popleft()

        if degree[u] != 1:
            continue

        for v in graph[u]:
            if degree[v] == 0:
                continue

            if arr[u] < arr[v]:
                degree[u] = 0
                degree[v] -= 1
                ans -= 1

                if degree[v] == 1:
                    q.append(v)

            break

    print(ans)


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()