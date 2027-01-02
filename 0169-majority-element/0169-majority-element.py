class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
        #TC=O(n log n) SC=O(1)
        # nums.sort()
        # return nums[len(nums)//2]

        #TC=O(n) SC=O(k)
        counter = {}
        for n in nums:
            counter[n] = 1 + counter.get(n,0)
            if counter[n]>len(nums)//2:
                return n

        #Boyer-Moore Voting Algo
        # TC=O(n) SC=O(1)
        # counter = 0
        # value = nums[0]
        # for num in nums:
        #     if counter ==0:
        #         value = num
        #     if num == value:
        #         counter +=1
        #     else:
        #         counter-=1
        # return value