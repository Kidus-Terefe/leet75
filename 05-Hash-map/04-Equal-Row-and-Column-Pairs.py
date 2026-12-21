class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        count = 0
        n = len(grid)

        for i in range(n):
            for j in range(n):
                if grid[i] == [grid[x][j] for x in range(n)]:
                    count += 1

        return count
    