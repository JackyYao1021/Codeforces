from collections import defaultdict
def solve():
    n = int(input())
    op = []
    registers = []
    for i in range(n):
        command = input()
        if command.startswith("S"):
            op.append(command[0])
            registers.append(0)
        else:
            op.append(command[0])
            registers.append(int(command.split()[1]))
    
    prefix_sum = [0] * (n + 1)
    prefix_cnt = [0] * (n + 1)
    # print(op)
    # print(registers)
    order = True
    for i in range(len(op)):
        if op[i] == "S":
            order = not order
            prefix_sum[i+1] = prefix_sum[i]
            prefix_cnt[i+1] = prefix_cnt[i] + 1
        else:
            if order:
                prefix_sum[i+1] = prefix_sum[i] + registers[i]
                prefix_cnt[i+1] = prefix_cnt[i]
            else:
                prefix_sum[i+1] = prefix_sum[i] - registers[i]
                prefix_cnt[i+1] = prefix_cnt[i]
    ans = 0
    
    visited = defaultdict(int)
    for i in range(n+1):
        state = (prefix_sum[i], prefix_cnt[i]%2)
        ans += visited[state]
        visited[state] += 1
        
    print(ans)
            

if __name__ == "__main__":
    t = int(input())
    for i in range(t):
        solve()