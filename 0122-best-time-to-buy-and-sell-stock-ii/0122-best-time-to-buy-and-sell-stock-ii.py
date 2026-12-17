class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        sub = prices[0]
        profit = 0
        for i in prices :
            if i-sub > 0 :
                profit += (i-sub)
            sub = i   
        return profit
