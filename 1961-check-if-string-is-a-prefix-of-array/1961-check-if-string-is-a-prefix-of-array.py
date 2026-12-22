class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        comp = ""
        l = len(s)
        for i in words :
            comp += i
            if len(comp) == l and comp == s:
                return True
            if len(comp) > l :
                return False
        return False
                