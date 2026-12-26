class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        m = {}
        for i in magazine :
            m[i] = m.get(i,0) + 1
        for i in ransomNote :
            if i in m :
                m[i] -= 1
            else :
                return False
            if m[i] == 0 :
                del m[i]
        return True
            