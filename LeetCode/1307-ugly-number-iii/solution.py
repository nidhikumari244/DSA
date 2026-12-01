class Solution(object):
    def nthUglyNumber(self, n, a, b, c):

        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)

        abc = lcm(ab, c)

        low = 1
        high = 2 * 10**9

        while low < high:
            mid = (low + high) // 2

            count = mid // a + mid // b + mid // c
            count -= mid // ab + mid // bc + mid // ac
            count += mid // abc

            if count >= n:
                high = mid
            else:
                low = mid + 1

        return low
