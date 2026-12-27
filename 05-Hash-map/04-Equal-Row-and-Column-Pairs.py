class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        count = 0
        n = len(grid)
        rows = {}

        # Store row frequencies
        for row in grid:
            key = tuple(row)

            if key in rows:
                rows[key] += 1
            else:
                rows[key] = 1

        # Check each column
        for j in range(n):
            column = []

            for i in range(n):
                column.append(grid[i][j])

            key = tuple(column)

            if key in rows:
                count += rows[key]

        return count