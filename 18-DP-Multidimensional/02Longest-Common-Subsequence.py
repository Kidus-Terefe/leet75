class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [0] * (len(text2) + 1)

        for a in text1:
            diagonal = 0

            for j, b in enumerate(text2, 1):
                above = dp[j]

                if a == b:
                    dp[j] = diagonal + 1
                elif dp[j-1] > above:
                    dp[j] = dp[j-1]

                diagonal = above

        return dp[-1]
