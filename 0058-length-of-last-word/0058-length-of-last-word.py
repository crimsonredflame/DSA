class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = s.strip()
        ctr = 0
        for i in s[::-1] :
            if i == ' ' :
                break
            ctr+=1
        return ctr