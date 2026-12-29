class Solution(object):
    def numMatchingSubseq(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: int
        """

        # def upper(arr,prev) :
        #     l=len(arr)
        #     low,high,ans = 0,l-1,l
        #     while low <= high :
        #         mid = (low+high)//2
        #         if arr[mid] > prev :
        #             ans = mid
        #             high = mid-1
        #         else :
        #             low = mid+1
        #     return ans

        m = {}
        for i,ch in enumerate(s) :
            m.setdefault(ch, []).append(i)
        res = 0
        for i in words :
            prev = -1
            for j in i :
                if j not in m :
                    break
                arr = m[j]
                #bisect right works same as upper bound
                idx = bisect_right(arr,prev)
                if idx == len(arr) :
                    break
                prev = arr[idx]
            #using for else in this code where the else statement only runs if the loop terminates without break statement
            else :
                res+=1
        return res