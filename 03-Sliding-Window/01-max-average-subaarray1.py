class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        initial_sum = sum(nums[:k])
        max_sum = initial_sum

        for i in range(k, len(nums)):
            initial_sum += nums[i] - nums[i - k]
            max_sum = max(initial_sum, max_sum)

        return max_sum / k