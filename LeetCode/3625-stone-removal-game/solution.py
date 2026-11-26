class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """

        k = 10
        alice_turn = True
        while k > 0 and n >= k:
            n -= k
            k -= 1
            alice_turn = not alice_turn
        # The player whose turn it is now can't move and loses
        return not alice_turn
