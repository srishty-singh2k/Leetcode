class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        if(len(nums)==0):
            return 0
        
        #TC=O(n) SC=O(1)
        maxSum=nums[0]
        currSum=nums[0]
        for i in range(1,len(nums)):
            currSum = max(nums[i],currSum+nums[i])
            maxSum = max(maxSum, currSum)
        return maxSum


