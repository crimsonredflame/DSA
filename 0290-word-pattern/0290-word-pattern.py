class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        words = s.split()
        if len(words) != len(pattern) :
            return False
        m1,m2 = {},{}
        for i in range(len(words)) :
            if words[i] not in m1 :
                m1[words[i]] = i
            if pattern[i] not in m2 :
                m2[pattern[i]] = i
            if m1[words[i]] != m2[pattern[i]] :
                return False
        return True