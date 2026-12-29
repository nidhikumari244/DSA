class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        full = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0
        for mask in range(1 << n):
            if dp[mask] < 0:
                continue
            pos = bin(mask).count('1') + 1
            for v in range(n):
                if mask >> v & 1:
                    continue
                if pre[v] & mask != pre[v]:
                    continue
                nxt = mask | (1 << v)
                val = dp[mask] + score[v] * pos
                if val > dp[nxt]:
                    dp[nxt] = val
        return dp[full]
