class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        built = ""
        for w in words:
            built += w
            if len(built) >= len(s):
                return built == s
        return False
