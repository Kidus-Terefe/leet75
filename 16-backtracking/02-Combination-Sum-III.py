class Solution:
    def combinationSum3(self, k, n):
        result = []
        path = []

        def backtrack(start, total):
            if len(path) == k:
                if total == n:
                    result.append(path[:])
                return

            for num in range(start, 10):
                if total + num > n:
                    break

                path.append(num)
                backtrack(num + 1, total + num)
                path.pop()

        backtrack(1, 0)
        return result