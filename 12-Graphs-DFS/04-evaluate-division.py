class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        graph = {}

        for i in range(len(equations)):
            a, b = equations[i]

            if a not in graph:
                graph[a] = []
            if b not in graph:
                graph[b] = []

            graph[a].append((b, values[i]))
            graph[b].append((a, 1 / values[i]))

        answer = []

        for a, b in queries:
            if a not in graph or b not in graph:
                answer.append(-1.0)
                continue

            stack = [(a, 1.0)]
            visited = set()
            result = -1.0

            while stack:
                node, product = stack.pop()

                if node == b:
                    result = product
                    break

                if node not in visited:
                    visited.add(node)

                    for neighbor, value in graph[node]:
                        if neighbor not in visited:
                            stack.append((neighbor, product * value))

            answer.append(result)

        return answer