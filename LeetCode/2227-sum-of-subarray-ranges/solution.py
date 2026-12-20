class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = 0
        for i in range(n):
            lo = hi = nums[i]
            for j in range(i + 1, n):
                lo = min(lo, nums[j])
                hi = max(hi, nums[j])
                total += hi - lo
        return total
