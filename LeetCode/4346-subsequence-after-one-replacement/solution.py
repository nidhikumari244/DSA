class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        m, n = len(s), len(t)
        INF = n + 1

        # L[i]: next free index in t after matching s[:i] greedily from the left
        L = [INF] * (m + 1)
        L[0] = 0
        pos = 0
        for i in range(m):
            while pos < n and t[pos] != s[i]:
                pos += 1
            if pos == n:
                break
            pos += 1
            L[i + 1] = pos

        # R[i]: latest start index in t such that s[i:] still matches; -1 if impossible
        R = [-1] * (m + 1)
        R[m] = n
        pos = n - 1
        for i in range(m - 1, -1, -1):
            while pos >= 0 and t[pos] != s[i]:
                pos -= 1
            if pos < 0:
                break
            R[i] = pos
            pos -= 1

        if L[m] <= n:
            return True
        for i in range(m):
            if L[i] < R[i + 1]:
                return True
        return False
