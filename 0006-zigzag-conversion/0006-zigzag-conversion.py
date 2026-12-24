class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        #remember formulas increment = 2*(no. of rows - 1)
        if numRows == 1 : return s
        res = ""    
        for i in range(numRows) :
            increment = 2*(numRows-1)
            for j in range(i,len(s),increment) :
                res += s[j]
                if i > 0 and i < numRows - 1 and j+increment - 2*i < len(s) :
                    res+= s[j+increment - 2*i]
        return res

