from collections import defaultdict


def solve():
    n, m, p = map(int, input().split())
    graph = defaultdict(list)
    for _ in range(m):
        a, b, c = map(int, input().split())
        graph[a].append((b, c))

    # Dijkstra's algorithm to find the shortest path from 1 to N and maximum coins collected
    dist = [float('inf')] * (n + 1)
    coins = [0] * (n + 1)
    dist[1] = 0
    queue = [(0, 1)]
    while queue:
        time, node = queue.pop(0)
        for neighbor, coin in graph[node]:
            new_time = time + 1
            new_coins = coins[node] + coin
            if new_time < dist[neighbor] or (new_time == dist[neighbor] and new_coins > coins[neighbor]):
                dist[neighbor] = new_time
                coins[neighbor] = new_coins
                queue.append((new_time, neighbor))

    # Check if N can be reached
    if dist[n] == float('inf'):
        return -1

    # Calculate maximum score
    max_score = coins[n] - p * dist[n]

    # Check for infinite score
    for neighbor, coin in graph[n]:
        if neighbor == n:
            return -1

    return max_score


print(solve())
