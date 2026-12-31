class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        i,j=0,0
        while (i<len(nums)):
            if nums[i]==val:
                i=i+1
                continue
            else:
                nums[i],nums[j]=nums[j],nums[i]
                i=i+1
                j=j+1
                
        return j


