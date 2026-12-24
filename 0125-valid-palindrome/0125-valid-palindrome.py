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
        if check == check[::-1] : return True
        return False