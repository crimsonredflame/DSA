class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        m = {}
        l = len(s)
        for i in s :
            m[i] = m.get(i,0) + 1
        m = sorted(m.values())
        extra = max(0,len(m)-k)
        return sum(m[:extra])
