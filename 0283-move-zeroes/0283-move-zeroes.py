class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        #TC=O(n) SC=O(1) better
        left = 0
        right = 0
        while(right<len(nums)):
            if nums[right]!=0:
                nums[left],nums[right]=nums[right],nums[left]
                left+=1
            right+=1

        #TC=O(n) SC=O(1)
        # left = 0
        # for n in nums:
        #     if n!=0:
        #         nums[left]=n
        #         left+=1
        # while(left<len(nums)):
        #     nums[left]=0
        #     left+=1
        