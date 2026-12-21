class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        #TC=O(n)
        # n=len(nums)
        # exSum = (n*(n+1))//2
        # currSum = 0
        # for num in nums:
        #     currSum+=num
        # return exSum-currSum
        
        #TC=O(n) better
        xor = 0
        for i in range(len(nums)+1):
            xor = xor^i
        for num in nums:
            xor=xor^num
        return xor