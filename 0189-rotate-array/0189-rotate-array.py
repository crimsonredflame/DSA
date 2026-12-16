class Solution(object):
    def reverse(self,nums,a,b) :
        for i in range(a,(a+b)/2 + 1) :
            temp = nums[i]
            nums[i] = nums[b-(i-a)]
            nums[b-(i-a)] = temp

    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k %= n
        self.reverse(nums,0,n-1)
        self.reverse(nums,0,k-1)
        self.reverse(nums,k,n-1)
        