class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s = s.lower()
        check = ""
        for i in s :
            if i.isalnum() :
                check+=i
        for i in range(len(check)-1//2) :
            if check[i] != check[len(check)-1-i] :
                return False
        return True