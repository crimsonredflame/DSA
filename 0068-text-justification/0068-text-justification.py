class Solution(object):
    def fullJustify(self, words, maxWidth):
        """
        :type words: List[str]
        :type maxWidth: int
        :rtype: List[str]
        """
        res = []
        s = words[0]
        cnt = 0
        st = 0
        for i in range(1,len(words)) :
            dummy = s + " " + words[i]
            if len(dummy) > maxWidth :
                if cnt == 0:
                    res.append(s+" "*(maxWidth-len(s)))
                else :
                    diff = maxWidth - (len(s) - cnt)
                    q = diff // (cnt)
                    rem = diff % (cnt)
                    appe = ""
                    for j in range(st,i-1) :
                        appe += words[j] + " "*(q + (1 if rem>0 else 0))
                        rem-=1
                    appe += words[i-1]
                    res.append(appe)
                st = i
                cnt = 0
                s = words[i]
            else :
                s = dummy
                cnt += 1
        res.append(s+" "*(maxWidth-len(s)))
        return res