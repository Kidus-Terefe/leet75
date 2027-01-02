class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = list(range(len(word2) + 1))

        for i, a in enumerate(word1, 1):
            diagonal = dp[0]
            dp[0] = i

            for j, b in enumerate(word2, 1):
                above = dp[j]

                if a == b:
                    dp[j] = diagonal
                else:
                    best = diagonal

                    if above < best:
                        best = above
                    if dp[j-1] < best:
                        best = dp[j-1]

                    dp[j] = best + 1

                diagonal = above

        return dp[-1]
