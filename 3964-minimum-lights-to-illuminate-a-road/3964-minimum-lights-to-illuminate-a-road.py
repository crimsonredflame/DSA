class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        #difference array technique
        l = len(lights)
        diff = [0]*l
        for i in range(l) :
            if lights[i] != 0 :
                le = max(0,i-lights[i])
                r = min(l-1,i+lights[i])
                diff[le] += 1
                if r + 1 < l:
                    diff[r + 1] -= 1
        cnt , cumsum = 0 , 0
        for i in range(l) :
            cumsum += diff[i]
            if cumsum == 0:
                cnt += 1
                cumsum = 1
                if i + 3 < l:
                    diff[i + 3] -= 1
        return cnt
