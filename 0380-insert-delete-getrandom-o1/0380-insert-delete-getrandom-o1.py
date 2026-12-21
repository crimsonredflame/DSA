class RandomizedSet(object):

    def __init__(self):
        self.mylist = []
        self.mymap = {}
    def insert(self, val):
        """
        :type val: int
        :rtype: bool
        """
        if val in self.mymap :
            return False
        self.mymap[val] = len(self.mylist)
        self.mylist.append(val)
        return True

    def remove(self, val):
        """
        :type val: int
        :rtype: bool
        """
        if val not in self.mymap :
            return False
        i = self.mymap[val]
        lastval = self.mylist[-1]
        self.mylist[-1], self.mylist[i] = self.mylist[i],self.mylist[-1]
        self.mylist.pop()
        self.mymap[lastval] = i
        del self.mymap[val]

        return True

    def getRandom(self):
        """
        :rtype: int
        """
        return random.choice(self.mylist)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()