class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        bul = [0]*100
        for i in bulbs :
            if bul[i-1] == 0 : bul[i-1] = 1
            else : bul[i-1] = 0

        res = []
        for i in range(100) :
            if bul[i] == 1 :
                res.append(i+1)
        return res