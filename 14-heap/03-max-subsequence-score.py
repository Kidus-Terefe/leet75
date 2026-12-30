class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        import heapq

        pairs = sorted(range(len(nums1)), key=lambda i: nums2[i], reverse=True)

        heap = []
        total = 0
        ans = 0

        for i in pairs:
            heapq.heappush(heap, nums1[i])
            total += nums1[i]

            if len(heap) > k:
                total -= heapq.heappop(heap)

            if len(heap) == k:
                ans = max(ans, total * nums2[i])

        return ans