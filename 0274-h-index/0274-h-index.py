class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        citations.sort(reverse=True)
        l = len(citations)
        cnt = 0
        for i in range(l):
            if i+1 > citations[i] :
                break
            cnt+=1
        return cnt