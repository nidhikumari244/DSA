class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0
            key = (i, j, diff)
            if key in memo:
                return memo[key]

            res = False
            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        res = True
                        break
            elif j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        res = True
                        break
            elif diff > 0:
                if j < m:
                    res = dfs(i, j + 1, diff - 1)
            elif diff < 0:
                if i < n:
                    res = dfs(i + 1, j, diff + 1)
            else:
                if i < n and j < m and s1[i] == s2[j]:
                    res = dfs(i + 1, j + 1, 0)

            memo[key] = res
            return res

        return dfs(0, 0, 0)
