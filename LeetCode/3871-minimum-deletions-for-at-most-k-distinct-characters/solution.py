from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = sorted(Counter(s).values())
        remove = len(freq) - k
        if remove <= 0:
            return 0
        return sum(freq[:remove])
