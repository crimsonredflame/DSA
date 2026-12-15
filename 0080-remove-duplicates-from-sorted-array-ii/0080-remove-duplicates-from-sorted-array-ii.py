class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # ctr = 0
        # ele = nums[0]
        # l = len(nums)
        # ptr = 0
        # for i in range(l) :
        #     if nums[i] == ele :
        #         if ctr < 2 :
        #             ctr += 1
        #             nums[ptr] = ele
        #             ptr+=1
        #     else :
        #         ele = nums[i]
        #         ctr = 1
        #         nums[ptr] = ele
        #         ptr+= 1
        # return ptr

        k = 0

        for num in nums:
            if k < 2 or num != nums[k - 2]:
                nums[k] = num
                k += 1

        return k