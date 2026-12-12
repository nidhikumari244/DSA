class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a = sorted((abs(x) for x in nums), reverse=True)
        return 100000 * a[0] * a[1]
