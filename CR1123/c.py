from collections import Counter, defaultdict

class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0



def get_prime_factors(num):
    divisors = []
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            divisors.append(i)
            while num % i == 0:
                num //= i
    if num > 1:
        divisors.append(num)
    return divisors

def find_max_divisor(n, divisors):
    for d in divisors:
        if n % d == 0:
            return d

def solve():
    n, x = map(int, input().split())
    arr = list(map(int, input().split()))
    if x == 1:
        print(0)
        return
    divisors = get_prime_factors(x)
    
    counter = Counter(arr)
    dp = defaultdict(int)
    ans = 0
    for k, v in counter.items():
        for d in divisors:
            if k % d == 0:
                dp[d] += v * k
    print(max(dp.values(), default=0))


if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()