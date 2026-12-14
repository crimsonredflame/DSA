class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        l = len(s)
        res = ""
        for i in range(0,l-1,2) :
            res += s[i]
            res += chr(ord(s[i])+int(s[i+1]))
        if l % 2 == 1:
            res += s[l-1]
        return res