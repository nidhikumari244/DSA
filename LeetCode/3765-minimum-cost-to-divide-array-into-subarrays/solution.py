class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0
        for r in range(1, n + 1):
            best = INF
            for l in range(r):
                val = dp[l] + P[r] * (C[r] - C[l]) + k * (C[n] - C[l])
                if val < best:
                    best = val
            dp[r] = best
        return dp[n]
