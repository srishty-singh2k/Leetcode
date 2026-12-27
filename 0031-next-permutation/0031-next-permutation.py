class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        pivot=len(nums)-2
        while(pivot>=0 and nums[pivot]>=nums[pivot+1]):
                pivot -= 1
        if (pivot<0):
            return nums.reverse()
        successor = len(nums)-1
        while(nums[pivot]>=nums[successor]):
            successor-=1
        nums[pivot],nums[successor]=nums[successor],nums[pivot]
        nums[pivot+1:]=nums[pivot+1:][::-1]
        
                

        