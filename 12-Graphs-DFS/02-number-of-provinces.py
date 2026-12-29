class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        visited = set()
        count = 0

        for i in range(n):
            if i not in visited:
                count += 1
                stack = [i]
                visited.add(i)

                while stack:
                    city = stack.pop()

                    for j in range(n):
                        if isConnected[city][j] == 1 and j not in visited:
                            visited.add(j)
                            stack.append(j)

        return count