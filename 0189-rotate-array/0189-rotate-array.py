class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k=k%len(nums)
        # #TC=O(n) SC=O(1)
        nums[:] = nums[::-1]
        nums[:k] = nums[:k][::-1]
        nums[k:] = nums[k:][::-1]

        #TC=O(n) SC=O(n)
        # n=len(nums)
        # sub = nums[:n-k]
        # for i in range(k):
        #     nums[i]=nums[n-k+i]
        # print(nums)
        # nums[k:]=sub[:]
