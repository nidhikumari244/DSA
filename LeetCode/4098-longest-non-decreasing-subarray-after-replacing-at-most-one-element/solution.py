class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        L = [1] * n
        R = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                L[i] = L[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1

        ans = 1
        for i in range(n):
            left = L[i - 1] if i > 0 else 0
            right = R[i + 1] if i < n - 1 else 0
            ans = max(ans, left + 1, right + 1)
            if i > 0 and i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left + 1 + right)
        return ans
