import random

class Solution(object):
    def smallestUniqueSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        MOD = (1 << 61) - 1
        BASE = random.randrange(10**6, MOD - 1)

        # prefix hashes and powers of BASE
        h = [0] * (n + 1)
        pw = [1] * (n + 1)
        for i in range(n):
            h[i + 1] = (h[i] * BASE + (nums[i] % MOD) + 1) % MOD
            pw[i + 1] = (pw[i] * BASE) % MOD

        def has_unique(L):
            cnt = {}
            for i in range(n - L + 1):
                v = (h[i + L] - h[i] * pw[L]) % MOD
                cnt[v] = cnt.get(v, 0) + 1
            for c in cnt.values():
                if c == 1:
                    return True
            return False

        lo, hi = 1, n  # length n is always unique
        while lo < hi:
            mid = (lo + hi) // 2
            if has_unique(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
