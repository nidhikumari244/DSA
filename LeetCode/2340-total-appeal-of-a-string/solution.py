class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        last = {}
        total = 0
        for i, ch in enumerate(s):
            prev = last.get(ch, -1)
            total += (i - prev) * (n - i)
            last[ch] = i
        return total
