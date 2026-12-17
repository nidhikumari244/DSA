class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        A = [1] * n
        B = [1] * n
        A[1] = 2
        for j in range(2, n):
            if nums[j] - nums[j - 1] == nums[j - 1] - nums[j - 2]:
                A[j] = A[j - 1] + 1
            else:
                A[j] = 2
        B[n - 2] = 2
        for j in range(n - 3, -1, -1):
            if nums[j + 1] - nums[j] == nums[j + 2] - nums[j + 1]:
                B[j] = B[j + 1] + 1
            else:
                B[j] = 2

        ans = max(A)
        for i in range(n):
            if i > 0:
                ans = max(ans, A[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, B[i + 1] + 1)
            if 0 < i < n - 1:
                gap = nums[i + 1] - nums[i - 1]
                d1 = d2 = None
                if i >= 2:
                    d1 = nums[i - 1] - nums[i - 2]
                if i + 2 < n:
                    d2 = nums[i + 2] - nums[i + 1]
                if d1 is not None and gap == 2 * d1:
                    ans = max(ans, A[i - 1] + 2)
                    if d2 == d1:
                        ans = max(ans, A[i - 1] + 1 + B[i + 1])
                if d2 is not None and gap == 2 * d2:
                    ans = max(ans, B[i + 1] + 2)
        return ans
