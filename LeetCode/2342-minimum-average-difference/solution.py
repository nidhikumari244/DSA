class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best = float('inf')
        ans = 0
        for i in range(n):
            prefix += nums[i]
            left = prefix // (i + 1)
            right_count = n - i - 1
            right = (total - prefix) // right_count if right_count else 0
            diff = abs(left - right)
            if diff < best:
                best = diff
                ans = i
        return ans
