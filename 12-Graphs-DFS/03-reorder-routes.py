class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]

        for a, b in connections:
            graph[a].append((b, 1))
            graph[b].append((a, 0))

        visited = [False] * n
        stack = [0]
        visited[0] = True
        count = 0

        while stack:
            node = stack.pop()

            for neighbor, cost in graph[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    count += cost
                    stack.append(neighbor)

        return count