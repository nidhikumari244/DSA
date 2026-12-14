class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def count(g):
            m, n = len(g), len(g[0])
            dp = [[0] * n for _ in range(m)]
            total = 0
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 0:
                        continue
                    if i == m - 1 or j == 0 or j == n - 1:
                        dp[i][j] = 1
                    else:
                        dp[i][j] = 1 + min(dp[i + 1][j - 1],
                                           dp[i + 1][j],
                                           dp[i + 1][j + 1])
                    total += dp[i][j] - 1
            return total

        return count(grid) + count(grid[::-1])
