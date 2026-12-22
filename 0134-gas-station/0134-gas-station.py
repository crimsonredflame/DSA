class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """
        if sum(gas) < sum(cost) :
            return -1
        l = len(gas)
        ret = 0
        idx = 0
        for i in range(l) :
            ret += gas[i] - cost[i]
            if ret < 0 :
                ret = 0
                idx = i + 1
        return idx