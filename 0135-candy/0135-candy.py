class Solution(object):
    def candy(self, ratings):
        """
        :type ratings: List[int]
        :rtype: int
        """
        l = len(ratings)
        res = [1]*l
        for i in range(1,l) :
            if ratings[i-1] < ratings[i] :
                res[i] = res[i-1] + 1
        for i in range(l-2,-1,-1) :
            if ratings[i+1] < ratings[i] :
                res[i] = max(res[i], res[i+1]+1)
        return sum(res)