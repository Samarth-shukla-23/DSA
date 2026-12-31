class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        res=[]
        for i in nums:
            if i == val:
                continue
            else:
                res.append(i)
        k = len(res)
        nums[:]= res
        return k

