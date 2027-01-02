class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 1)

        for i in range(1, len(nums) + 1):
            take = nums[i-1]

            if i > 1:
                take += dp[i-2]

            skip = dp[i-1]

            dp[i] = max(take, skip)

        return dp[len(nums)]