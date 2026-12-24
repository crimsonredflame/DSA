class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        if haystack == needle :
            return 0
        l = len(haystack)
        length = len(needle)
        for i in range(l) :
            if haystack[i:i+length] == needle :
                return i
        return -1